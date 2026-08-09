parser grammar UniContractGrammar;
options { 
    tokenVocab=UniContractLexer; 
    caseInsensitive = true;
}

contract
    : import_rule* namespace* EOF
    ;

import_rule
    : DOCUMENT_LINE* 'import' qualifiedName
    ;

namespace
    : DOCUMENT_LINE* 'namespace' qualifiedName '{' namespace_elements* '}'
    ;

namespace_elements
    : interface
    | enum
    ;
   
interface
    : DOCUMENT_LINE* 'interface' IDENTIFIER generic? inherits* '{' interface_element* '}'
    ;

    interface_element
        : interface_method
        | interface_property
        | enum
        ;
        
        interface_property
            : DOCUMENT_LINE* 'readonly'? 'property' IDENTIFIER ':' type
            ;

   
        interface_method
            : DOCUMENT_LINE* 'async'? 'method' IDENTIFIER generic? '(' (interface_method_param? (',' interface_method_param)*) ')' ('=>' type )?
            ;

        interface_method_param
            : DOCUMENT_LINE* IDENTIFIER ':' type
            ;

// A trailing '?' says the value MAY BE ABSENT, and that is a statement about the contract rather
// than about any one language: `Find` either finds something or it does not, and every generated
// language has to be told so in its own way. Without it a caller has to guess, and the languages
// that could have warned them do not.
type
    : primitive_type QUESTION?
    | reference_type QUESTION?
    | list_type QUESTION?
    | map_type QUESTION?
    ;
    
    primitive_type
        : 'integer'
        | 'number'
        | 'float'
        | 'date'
        | 'time'
        | 'dateTime'
        | 'string'
        | 'boolean'
        | 'bytes'
        | 'stream'
        | 'any'
        ;

    reference_type
        : qualifiedName generic?
        ;

    list_type
        : 'list' '[' type ']'
        ;

    map_type
        : 'map' '[' type ',' type ']'
        ;
        
qualifiedName 
    : IDENTIFIER ('.' IDENTIFIER)* 
    ;

inherits
    : 'inherits' reference_type (',' reference_type)*
    ;

enum
    : DOCUMENT_LINE* 'enum' IDENTIFIER '{' enum_element? (',' enum_element)* '}'
    ;

    enum_element
        : DOCUMENT_LINE* IDENTIFIER
        ;

generic
    : '<' generic_type (',' generic_type )* '>'
    ;

    generic_type
        : IDENTIFIER ('constraint' qualifiedName)? 'instantiable'?
        ;

