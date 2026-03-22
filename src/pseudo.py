from src.utils import parse_immediate

# Pseudo-Instrucciones
def pseudo_instr(mnemonic, ops, symtab=None, current_addr=0):

    # - - - - nop - - - - #
    if mnemonic == "nop":
        return [("addi", ["x0", "x0", "0"])]
    
    # - - - - mv - - - - #
    elif mnemonic == "mv":
        return [("addi", [ops[0], ops[1], "0"])]
    
    # - - - - not - - - - #
    elif mnemonic == "not":
        return [("xori", [ops[0], ops[1], "-1"])]
    
    # - - - - neg - - - - #
    elif mnemonic == "neg":
        return [("sub", [ops[0], "x0", ops[1]])]
    
    # - - - - seqz - - - - #
    elif mnemonic == "seqz":
        return [("sltiu", [ops[0], ops[1], "1"])]
    
    # - - - - snez - - - - #
    elif mnemonic == "snez":
        return [("sltu", [ops[0], "x0", ops[1]])]
    
    # - - - - sltz - - - - #
    elif mnemonic == "sltz":
        return [("slt", [ops[0], ops[1], "x0"])]
    
    # - - - - li - - - - #
    elif mnemonic == "li":
        imm = parse_immediate(ops[1], symtab, current_addr)

        # CAso -> cabe en 12 bits
        if -2048 <= imm <= 2047:
            return [("addi", [ops[0], "x0", str(imm)])]
        
        # Caso -> Inmediato grande
        hi = (imm + (1 << 11)) >> 12
        lo = imm & 0xFFF

        if lo == 0:
            return [("lui", [ops[0], str(hi)])]
        else:
            return[
                ("lui", [ops[0], str(hi)]),
                ("addi", [ops[0], ops[0], str(lo)])
            ]

    # - - - - la - - - - #
    elif mnemonic == "la":
        label = ops[1]
        return [
            ("lui", [ops[0], f"%hi({label})"]),
            ("addi", [ops[0], ops[0], f"%lo({label})"])
        ]
    
    # - - - - lb, lh, lw con simbolo - - - - #
    elif mnemonic in ["lb", "lh", "lw"] and len(ops) == 2:
        rd, label = ops
        return[
            ("lui", [rd, f"%hi({label})"]),
            ("addi", [rd, rd, f"%lo({label})"]),
            (mnemonic, [rd, "0(" + rd + ")"])
        ]
    
    # - - - - sb, sh, sw con simbolo - - - - #
    elif mnemonic in ["sb", "sh", "sw"] and len(ops) == 3:
        rs, label, rt = ops
        return[
            ("lui", [rt, f"%hi({label})"]),
            ("addi", [rt, rt, f"%lo({label})"]),
            (mnemonic, [rs, f"0({rt})"])
        ]
    
    return None

# Tamaño de las pseudo instrucciones (la necesito para la primera pasada).
def pseudo_size(mnemonic, ops):

    if mnemonic == "li":
        try:
            imm = int(ops[1], 0)
            if -2048 <= imm <= 2047:
                return 1
            else:
                return 2
        except:
            return 2

    elif mnemonic in ["nop", "mv", "not", "neg", "seqz", "snez", "sltz"]:
        return 1

    elif mnemonic == "la":
        return 2

    elif mnemonic in ["lb","lh","lw"]:
        return 3

    elif mnemonic in ["sb","sh","sw"]:
        return 3

    return None
