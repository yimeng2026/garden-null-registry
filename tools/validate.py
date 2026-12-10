"""极简 JSON 校验器（无第三方依赖）：覆盖本仓 schema 实际用到的关键字。
用法：python tools/validate_schema.py <schema.json> <data.json>
完整 JSON Schema 校验请使用 jsonschema 库（pip install jsonschema），本工具只做
门禁级检查（required/additionalProperties/enum/pattern/数值边界）。
"""
import json
import re
import sys


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def check(inst, sch, path="$"):
    t = sch.get("type")
    if t == "object":
        if not isinstance(inst, dict):
            fail("%s: expected object" % path)
        for k in sch.get("required", []):
            if k not in inst:
                fail("%s: missing required %s" % (path, k))
        props = sch.get("properties", {})
        if sch.get("additionalProperties") is False:
            extra = [k for k in inst if k not in props]
            if extra:
                fail("%s: undeclared keys %s" % (path, extra))
        for k, v in inst.items():
            if k in props:
                check(v, props[k], path + "." + k)
    elif t == "integer":
        if not isinstance(inst, int) or isinstance(inst, bool):
            fail("%s: expected integer, got %r" % (path, inst))
    elif t == "number":
        if not isinstance(inst, (int, float)) or isinstance(inst, bool):
            fail("%s: expected number, got %r" % (path, inst))
        if "exclusiveMinimum" in sch and not inst > sch["exclusiveMinimum"]:
            fail("%s: must be > %r" % (path, sch["exclusiveMinimum"]))
        if "minimum" in sch and not inst >= sch["minimum"]:
            fail("%s: must be >= %r" % (path, sch["minimum"]))
    elif t == "string":
        if not isinstance(inst, str):
            fail("%s: expected string" % path)
        if "pattern" in sch and not re.fullmatch(sch["pattern"], inst):
            fail("%s: pattern mismatch (%r)" % (path, inst))
        if "minLength" in sch and len(inst) < sch["minLength"]:
            fail("%s: too short" % path)
    if "enum" in sch and inst not in sch["enum"]:
        fail("%s: value %r not in enum %s" % (path, inst, sch["enum"]))


if __name__ == "__main__":
    sch = json.load(open(sys.argv[1], encoding="utf-8"))
    data = json.load(open(sys.argv[2], encoding="utf-8"))
    check(data, sch)
    print("schema validation OK")
