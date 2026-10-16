"""CLI contracts and parsers. No subprocesses or network activity on import."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import math
from pathlib import Path
import re

MODELS = {'haiku': 'haiku', 'luna': 'gpt-6-luna', 'gemini': 'gemini-3.8-flash-high'}
BINARIES = {'haiku': 'claude', 'luna': 'codex', 'gemini': 'agy'}
ANSWER_ONLY = 'Answer only. Do not use tools, shell commands, skills, or external sources.'


def command(lane, prompt, source, workspace, binary=None):
    """Keep source and frozen instructions intact; never set sampling parameters."""
    binary = binary or BINARIES[lane]
    if lane == 'haiku':
        return [binary, '-p', '--model', MODELS[lane], '--tools', '',
                '--strict-mcp-config', '--mcp-config', '{"mcpServers":{}}',
                '--safe-mode', '--disable-slash-commands', '--no-session-persistence',
                '--system-prompt', prompt, '--output-format', 'json'], source
    if lane == 'luna':
        system_file = workspace / 'system.txt'
        system_file.write_text(prompt, encoding='utf-8')
        argv = [binary, 'exec', '-m', MODELS[lane], '-s', 'read-only', '--json',
                '--ephemeral', '--skip-git-repo-check', '--ignore-user-config',
                '--ignore-rules', '-c', 'approval_policy="never"',
                '-c', 'model_provider="openai"', '-c', 'forced_login_method="chatgpt"',
                '-c', 'features.shell_tool=false', '-c', 'web_search="disabled"',
                '-c', 'features.apps=false', '-c', 'features.multi_agent=false',
                '-c', 'features.js_repl=false', '-c', 'features.hooks=false',
                '-c', 'project_doc_max_bytes=0',
                '-c', 'model_instructions_file=' + json.dumps(str(system_file)),
                '-c', 'developer_instructions=' + json.dumps(ANSWER_ONLY), '-']
        return argv, source
    agent = workspace / '.agents/agents/p6c-extract.md'
    agent.parent.mkdir(parents=True)
    agent.write_text('---\nname: p6c-extract\ndescription: Frozen M3 graph extraction\n'
                     'tools: []\nmainAgent: true\nsubagent: false\n'
                     'commandExecutionPolicy: "off"\ninheritMcp: false\nmcpServers: []\nskills: []\nplugins: []\n'
                     '---\n# System Prompt\n' + prompt, encoding='utf-8')
    return [binary, '-p', source, '--agent', 'p6c-extract', '--model', MODELS[lane],
            '--effort', 'high', '--output-format', 'stream-json',
            '--disable-slash-commands', '--mode', 'plan', '--sandbox'], ''


def integer(value):
    return value if type(value) is int and value >= 0 else None


def add_known(*values):
    return sum(values) if all(v is not None for v in values) else None


def events_from(raw):
    try:
        obj = json.loads(raw)
        return [obj] if isinstance(obj, dict) else []
    except ValueError:
        events = []
        for line in raw.splitlines():
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            if isinstance(obj, dict):
                events.append(obj)
        return events


def error_messages(value):
    """Extract error text without JSON wrappers that corrupt reset timestamps."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [text for key, child in value.items()
                if key in ('message', 'error', 'errors', 'result', 'detail', 'details', 'code', 'status', 'type')
                for text in error_messages(child)]
    if isinstance(value, list):
        return [text for child in value for text in error_messages(child)]
    return [str(value)] if type(value) in (int, float) else []


def retry_wait(text, events, current_time=None):
    """Only explicit server waits, never a guessed retry delay."""
    current_time = current_time or datetime.now(timezone.utc)
    waits = []
    def visit(obj):
        if isinstance(obj, dict):
            for key, value in obj.items():
                if key in ('retry_after', 'retry_after_seconds', 'retryAfterSeconds'):
                    if type(value) not in (int, float, str):
                        continue
                    try:
                        seconds = float(value)
                        if math.isfinite(seconds) and seconds >= 0:
                            waits.append(seconds)
                    except (ValueError, TypeError, OverflowError):
                        try:
                            waits.append(max(0, (parsedate_to_datetime(value) - current_time).total_seconds()))
                        except (ValueError, TypeError, OverflowError):
                            pass
                elif key in ('retry_after_ms', 'retryAfterMs'):
                    if type(value) in (int, float) and math.isfinite(value) and value >= 0:
                        waits.append(value / 1000)
                visit(value)
        elif isinstance(obj, list):
            for value in obj:
                visit(value)
    visit(events)
    for match in re.finditer(r'(?:retry[- ]after\s*[:=]?\s*|(?:try again|retry)\s+in\s+)'
                             r'((?:\d+(?:\.\d+)?\s*(?:milliseconds?|ms|seconds?|secs?|s|minutes?|mins?|m|hours?|hrs?|h)?\s*)+)', text, re.I):
        seconds = 0
        for number, unit in re.findall(r'(\d+(?:\.\d+)?)\s*(milliseconds?|ms|seconds?|secs?|s|minutes?|mins?|m|hours?|hrs?|h)?', match[1], re.I):
            factor = .001 if unit and unit.lower().startswith(('ms', 'millisecond')) else (
                60 if unit and unit.lower().startswith('m') else
                3600 if unit and unit.lower().startswith('h') else 1)
            seconds += float(number) * factor
        waits.append(seconds)
    # Codex quota messages also report an absolute reset time.
    for match in re.finditer(r'(?:try again|retry)\s+at\s+([^\n]+)', text, re.I):
        stamp = match[1].strip().rstrip('.')
        try:
            parsed = datetime.fromisoformat(stamp.replace('Z', '+00:00'))
            if parsed.tzinfo is not None:
                waits.append(max(0, (parsed - current_time).total_seconds()))
        except ValueError:
            # Codex renders quota resets in the CLI's local timezone.
            stamp = re.sub(r'(?<=\d)(st|nd|rd|th)\b', '', stamp, flags=re.I)
            for pattern in ('%b %d, %Y %I:%M %p', '%B %d, %Y %I:%M %p',
                            '%b %d, %Y %H:%M', '%B %d, %Y %H:%M'):
                try:
                    parsed = datetime.strptime(stamp, pattern).replace(tzinfo=current_time.tzinfo)
                    waits.append(max(0, (parsed - current_time).total_seconds()))
                    break
                except ValueError:
                    continue
    return max(waits) if waits else None


def parse(lane, stdout, stderr, returncode, current_time=None):
    events = events_from(stdout)
    result = dict(raw_output='', model_reported=None, tokens_in=None, tokens_out=None,
                  reasoning_tokens=None, cached_input_tokens=None, usage_reported=None,
                  terminal=False, errors=[], tool_activity=False, num_turns=None)
    errors = result['errors']
    gemini_text = ''
    for event in events:
        kind = event.get('type', event.get('event'))
        model = event.get('model') or event.get('model_name')
        if isinstance(model, str):
            result['model_reported'] = model
        if kind in ('error', 'turn.failed', 'response.failed'):
            errors.extend(error_messages(event))
        item = event.get('item', {})
        if isinstance(item, dict) and item.get('type') in (
                'command_execution', 'mcp_tool_call', 'web_search', 'file_change'):
            result['tool_activity'] = True
        message = event.get('message', {})
        if isinstance(message, dict):
            if isinstance(message.get('model'), str):
                result['model_reported'] = message['model']
            content = message.get('content')
            if isinstance(content, list) and any(isinstance(c, dict) and c.get('type') == 'tool_use' for c in content):
                result['tool_activity'] = True
        if lane == 'haiku' and (kind == 'result' or 'result' in event):
            result['terminal'] = True
            result['raw_output'] = event.get('result') if isinstance(event.get('result'), str) else ''
            result['num_turns'] = event.get('num_turns')
            if event.get('is_error') or event.get('subtype', 'success') != 'success':
                errors.extend(error_messages(event))
            usage = event.get('usage')
            if isinstance(usage, dict):
                result['usage_reported'] = usage
                result['tokens_in'] = add_known(integer(usage.get('input_tokens')),
                    integer(usage.get('cache_creation_input_tokens', 0)),
                    integer(usage.get('cache_read_input_tokens', 0)))
                result['cached_input_tokens'] = integer(usage.get('cache_read_input_tokens'))
                result['tokens_out'] = integer(usage.get('output_tokens'))
                result['reasoning_tokens'] = integer(usage.get('reasoning_tokens'))
            models = event.get('modelUsage')
            if isinstance(models, dict) and len(models) == 1:
                result['model_reported'] = next(iter(models))
        elif lane == 'luna':
            if kind == 'item.completed' and isinstance(item, dict) and item.get('type') == 'agent_message':
                result['raw_output'] = item.get('text') if isinstance(item.get('text'), str) else ''
            if kind == 'turn.completed':
                result['terminal'] = True
                usage = event.get('usage')
                if isinstance(usage, dict):
                    result['usage_reported'] = usage
                    result['tokens_in'] = integer(usage.get('input_tokens'))
                    result['tokens_out'] = integer(usage.get('output_tokens'))
                    result['cached_input_tokens'] = integer(usage.get('cached_input_tokens'))
                    details = usage.get('output_tokens_details')
                    result['reasoning_tokens'] = integer(details.get('reasoning_tokens')) if isinstance(details, dict) else integer(usage.get('reasoning_output_tokens', usage.get('reasoning_tokens')))
        elif lane == 'gemini':
            if kind == 'step_update' and isinstance(event.get('step_update'), dict):
                if event['step_update'].get('step_type') == 'tool':
                    result['tool_activity'] = True
                if event['step_update'].get('step_type') == 'agent_response':
                    delta = event['step_update'].get('text_delta')
                    if isinstance(delta, str):
                        gemini_text += delta
            if kind == 'result':
                terminal = event.get('result', event)
                if not isinstance(terminal, dict):
                    continue
                result['terminal'] = True
                result['raw_output'] = terminal.get('response') if isinstance(terminal.get('response'), str) and terminal['response'] else gemini_text
                result['num_turns'] = terminal.get('num_turns')
                model = terminal.get('model') or terminal.get('model_name')
                if isinstance(model, str):
                    result['model_reported'] = model
                if str(terminal.get('status', '')).upper() != 'SUCCESS':
                    errors.extend(error_messages(terminal))
                usage = terminal.get('usage')
                if isinstance(usage, dict):
                    result['usage_reported'] = usage
                    result['tokens_in'] = integer(usage.get('input_tokens'))
                    result['reasoning_tokens'] = integer(usage.get('thinking_tokens'))
                    result['tokens_out'] = (add_known(integer(usage.get('output_tokens')), result['reasoning_tokens'])
                                            if 'thinking_tokens' in usage else integer(usage.get('output_tokens')))
                    result['cached_input_tokens'] = integer(usage.get('cache_read_tokens'))
    error_text = '\n'.join([*errors, stderr, stdout if not result['terminal'] and not events else ''])
    # Successful answer text is never searched for quota phrases.
    limited = bool(re.search(r'(?i)rate[ _-]?limit|too many requests|\b429\b|quota|'
                             r'usage[_ ]limit|usage cap|resource[_ ]exhausted|hit your.*limit', error_text))
    result['retry_after_seconds'] = retry_wait(error_text, events, current_time) if limited else None
    result['transport_status'] = ('rate_limited' if limited else 'transport_error'
        if returncode != 0 or errors or not result['terminal'] or result['tool_activity']
        or (integer(result['num_turns']) is not None and result['num_turns'] > 1) else None)
    return result


def strip_json_fence(raw):
    """One surrounding ```json fence; no prose, nesting, or JSON repair."""
    match = re.fullmatch(r'\s*```json[^\S\r\n]*\r?\n(.*?)\r?\n```\s*', raw, re.S)
    return (match[1], True) if match else (raw, False)
