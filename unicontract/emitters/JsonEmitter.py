import json
import os
from typing import Any, Dict
from pathlib import Path
from unicontract.elements.Elements import *
from unicontract.Engine import Session


def DoEmit(session: Session, output_dir: str, configuration: Dict[str, str]):
    jsonEmmiter = JsonEmitter()

    indent = 4
    if "json.indent" in configuration:
        indent = int(configuration["json.indent"])

    ensure_ascii = True
    if "json.ensure_ascii" in configuration:
        ensure_ascii = bool(configuration["json.ensure_ascii"])

    sort_keys = False
    if "json.sort_keys" in configuration:
        sort_keys = bool(configuration["json.sort_keys"])

    json_result = jsonEmmiter.Emit(session, indent, ensure_ascii, sort_keys)
    json_path = os.path.join(output_dir, Path(session.source.fileName).stem + ".json")
    with open(json_path, "w") as file:
        file.write(json_result)
    return json_result


class JsonEmitter(ElementVisitor):
    def __init__(self, withLocation: bool = True):
        self.dict = {}
        self.withLocation = withLocation

    def Emit(self, session: Session, indent=4, ensure_ascii=True, sort_keys=False) -> str:
        data = session.main.visit(self, None)
        json_result = json.dumps(data,
                                 indent=indent,
                                 ensure_ascii=ensure_ascii,
                                 sort_keys=sort_keys)
        return json_result

    def visitContract(self, contract: contract, parentData: Any) -> Any:
        self.dict = {
            "$type": "contract",
            "imports": [],
            "namespaces": [],
        }
        return self.dict

    def visitNamespace(self,  namespace: namespace, parentData: Any) -> Any:
        data = {
            "$type": "namespace",
            "name": namespace.name.getText(),
            "enums": [],
            "interfaces": [],
        }
        parentData['namespaces'].append(data)
        return data

    def visitEnum(self, enum: enum, parentData: Any) -> Any:
        data = {
            "$type": "enum",
            "name": enum.name,
            "enum_elements": [],
        }
        parentData['enums'].append(data)
        return data

    def visitEnumElement(self, enum_element: enum_element, parentData: Any) -> Any:
        data = {
            "$type": "enum_element",
            "value": enum_element.value,
        }
        parentData['enum_elements'].append(data)
        return data

    def visitInterface(self, interface: interface, parentData: Any) -> Any:
        data = {
            "$type": "interface",
            "name": interface.name,
            "generic": {},
            "enums": [],
            "methods": [],
            "properties": [],
        }
        parentData['interfaces'].append(data)
        return data

    def visitInterfaceProperty(self, interface_property: interface_property, parentData: Any) -> Any:
        data = {
            "$type": "interface_property",
            "name": interface_property.name,
            "type": {},
            "isReadonly": interface_property.isReadonly,
        }
        parentData['properties'].append(data)
        return data

    def visitInterfaceMethod(self, interface_method: interface_method, parentData: Any) -> Any:
        data = {
            "$type": "interface_method",
            "name": interface_method.name,
            "generic": {},
            "params": [],
            "return_type": {},
            "isAsync": interface_method.isAsync,
        }
        parentData['methods'].append(data)
        return data

    def visitInterfaceMethodParam(self, interface_method_param: interface_method_param, parentData: Any) -> Any:
        data = {
            "$type": "interface_method_param",
            "name": interface_method_param.name,
            "type": {},
        }
        parentData['params'].append(data)
        return data

    def visitType(self, type: type, parentData: Any, memberName: str) -> Any:
        data = {
            "kind": str(type.kind),
            "is_optional": type.is_optional
        }
        parentData[memberName] = data
        return data

    def visitPrimitiveType(self, primtiveType: primitive_type, parentData: Any, memberName: str) -> Any:
        data = {
            "$type": "primitive_type",
            "kind": str(primtiveType.kind),
            "is_optional": primtiveType.is_optional,
            "primtiveKind": str(primtiveType.primtiveKind)
        }
        parentData[memberName] = data
        return data

    def visitReferenceType(self, reference_type: reference_type, parentData: Any, memberName: str) -> Any:
        data = {
            "$type": "reference_type",
            "kind": str(reference_type.kind),
            "is_optional": reference_type.is_optional,
            "reference_name": str(reference_type.reference_name.getText()),
            "generic": {}
        }
        parentData[memberName] = data
        return data

    def visitListType(self, list_type: list_type, parentData: Any, memberName: str) -> Any:
        data = {
            "$type": "list_type",
            "kind": str(list_type.kind),
            "is_optional": list_type.is_optional,
            "item_type": {}
        }
        parentData[memberName] = data
        return data

    def visitQueryType(self, query_type: query_type, parentData: Any, memberName: str) -> Any:
        data = {
            "$type": "query_type",
            "kind": str(query_type.kind),
            "is_optional": query_type.is_optional,
            "generic": {}
        }
        parentData[memberName] = data
        return data

    def visitMapType(self, map_type: map_type, parentData: Any, memberName: str) -> Any:
        data = {
            "$type": "map_type",
            "kind": str(map_type.kind),
            "is_optional": map_type.is_optional,
            "key_type": {},
            "value_type": {}
        }
        parentData[memberName] = data
        return data

    def visitHintedElement(self, hinted_element: hinted_base_element, parentData: Any) -> Any:
        parentData["document_lines"] = []
        return parentData

    def visitDocumentLine(self, document_line: str, parentData: Any) -> Any:
        parentData['document_lines'].append(document_line)

    def visitBaseElement(self, base_element: base_element, parentData: Any) -> Any:
        if (self.withLocation == True):
            data = {
                "fileName": base_element.fileName,
                "line": base_element.line,
                "column": base_element.column
            }
            parentData["location"] = data
            return data
        else:
            return None

    def visitGeneric(self, generic: generic, parentData: Any) -> Any:
        data = {
            "$type": "generic",
            "types": [],
        }
        parentData["generic"] = data
        return data

    def visitGenericType(self, generic_type: generic_type, parentData: Any) -> Any:
        data = {
            "$type": "generic_type",
            "type_name": generic_type.type_name,
            "constraint": generic_type.constraint.getText() if generic_type.constraint != None else ""
        }
        parentData["types"].append( data )
        return data

if __name__ == "__main__":
    pass
