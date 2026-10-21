"""Fail closed on the harness's OpenAI strict Structured Outputs subset.

https://developers.openai.com/api/docs/guides/structured-outputs
Only keywords used and locally validated by this harness are admitted. This is
deliberately narrower than the provider's subset; it is not a general validator.
"""
from jsonschema import Draft202012Validator, SchemaError


def validate(contract):
    supported = {'type', 'enum', 'properties', 'required', 'additionalProperties',
                 'items', 'minItems', 'minLength', 'pattern', 'minimum'}

    def fail(path, reason):
        raise ValueError("Invalid schema for response_format 'codex_output_schema': "
                         f"'{path}' {reason}. (invalid_json_schema)")

    def walk(node, path):
        if not isinstance(node, dict):
            fail(path, 'must be a schema object')
        if set(node) - supported:
            fail(path, 'uses keywords outside the harness strict subset: ' +
                 ', '.join(sorted(set(node) - supported)))
        kind = node.get('type')
        if kind == 'object' or 'properties' in node:
            if not isinstance(node.get('properties'), dict):
                fail(path + '.properties', 'is required for object schemas')
            if kind != 'object':
                fail(path + '.type', 'must explicitly be object')
            properties, required = node['properties'], node.get('required')
            if (not isinstance(required, list) or any(not isinstance(k, str) for k in required)
                    or len(required) != len(set(required)) or set(required) != set(properties)):
                fail(path + '.required', 'must list every property exactly once')
            if node.get('additionalProperties') is not False:
                fail(path + '.additionalProperties', 'must be false')
            for key, child in properties.items():
                walk(child, path + '.properties.' + key)
        elif kind == 'array':
            if 'items' not in node:
                fail(path + '.items', 'is required for array schemas')
            walk(node['items'], path + '.items')
        elif kind not in ('string', 'integer', 'number', 'boolean', 'null'):
            if kind is not None or not isinstance(node.get('enum'), list) or not node['enum']:
                fail(path, 'needs a supported type or nonempty enum')
        # No schema-valued keywords can hide nodes outside this traversal.
        for key in ('properties', 'required', 'additionalProperties'):
            if key in node and kind != 'object':
                fail(path + '.' + key, 'requires object type')
        if 'items' in node and kind != 'array':
            fail(path + '.items', 'requires array type')

    if not isinstance(contract, dict) or contract.get('type') != 'object':
        fail('schema', 'must have object type at the root')
    walk(contract, 'schema')
    try:
        Draft202012Validator.check_schema(contract)
    except SchemaError as exc:
        fail('schema', 'is not valid JSON Schema: ' + exc.message)
