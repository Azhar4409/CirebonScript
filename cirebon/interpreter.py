class Interpreter:
    def __init__(self):
        self.variables = {}
        # try to import motif modules (optional)
        try:
            from .motifs import megamendung
            self._megamendung = megamendung
        except Exception:
            # fallback if run as script from different cwd
            try:
                from cirebon.motifs import megamendung
                self._megamendung = megamendung
            except Exception:
                self._megamendung = None

    # ======================
    # VALUE
    # ======================
    def eval_value(self, token):
        t, v = token

        if t == "NUMBER":
            return int(v)

        if t == "STRING":
            return v.strip('"')

        if t == "IDENT":
            return self.variables.get(v, 0)

        return 0

    # ======================
    # ARITHMETIC EXPRESSION
    # ======================
    def eval_expression(self, tokens):
        expr = []
        i = 0

        while i < len(tokens):
            t, v = tokens[i]

            if t in ("NUMBER", "STRING", "IDENT"):
                expr.append(self.eval_value(tokens[i]))
            elif t == "OP":
                expr.append(v)

            i += 1

        # * dan /
        i = 0
        while i < len(expr):
            if expr[i] == "*":
                expr[i - 1] *= expr[i + 1]
                del expr[i:i + 2]
                i -= 1
            elif expr[i] == "/":
                expr[i - 1] /= expr[i + 1]
                del expr[i:i + 2]
                i -= 1
            else:
                i += 1

        # + dan -
        i = 0
        while i < len(expr):
            if expr[i] == "+":
                expr[i - 1] += expr[i + 1]
                del expr[i:i + 2]
                i -= 1
            elif expr[i] == "-":
                expr[i - 1] -= expr[i + 1]
                del expr[i:i + 2]
                i -= 1
            else:
                i += 1

        return expr[0] if expr else 0

    # ======================
    # CONDITION
    # ======================
    def eval_condition(self, tokens):
        left = self.eval_value(tokens[0])
        op = tokens[1][1]
        right = self.eval_value(tokens[2])

        if op == ">":
            return left > right
        if op == "<":
            return left < right
        if op == "==":
            return left == right

        return False

    # ======================
    # MAIN EXECUTION
    # ======================
    def run(self, tokens):
        i = 0

        while i < len(tokens):
            t, v = tokens[i]

            # ==================
            # VARIABLE
            # sing x itu 1 + 2
            # ==================
            if v == "sing":
                name = tokens[i + 1][1]

                expr = []
                j = i + 3
                while j < len(tokens) and tokens[j][1] not in (
                    "sing", "tulis", "ari", "ari beli", "wis"
                ):
                    expr.append(tokens[j])
                    j += 1

                self.variables[name] = self.eval_expression(expr)
                i = j
                continue

            # ==================
            # PRINT
            # ==================
            if v == "tulis":
                print(self.eval_value(tokens[i + 1]))
                i += 2
                continue

            # ==================
            # GAMBAR / MOTIF
            # usage: gambar megamendung [size] [model]
            # ==================
            if v == "gambar":
                name = tokens[i + 1][1]

                args = []
                j = i + 2
                # collect args until end of line or a control keyword
                while j < len(tokens) and tokens[j][0] != "NEWLINE" and tokens[j][1] not in (
                    "sing", "tulis", "ari", "ari beli", "wis"
                ):
                    # collect simple args (IDENT/STRING/NUMBER)
                    tt, vv = tokens[j]
                    if tt == "IDENT":
                        args.append(self.variables.get(vv, vv))
                    elif tt == "STRING":
                        args.append(vv.strip('"'))
                    elif tt == "NUMBER":
                        try:
                            args.append(int(vv))
                        except Exception:
                            args.append(vv)

                    j += 1

                # call supported motif functions
                if name == "megamendung" and self._megamendung:
                    size = args[0] if len(args) >= 1 else "gede"
                    model = args[1] if len(args) >= 2 else "klasik"
                    try:
                        self._megamendung.draw(size=size, model=model)
                    except Exception:
                        # ignore errors from motif drawing
                        pass
                    finally:
                        # add a blank line after each motif so they don't merge
                        print()

                i = j
                continue

            # ==================
            # IF / ELSE
            # ==================
            if v == "ari":
                cond = self.eval_condition(tokens[i + 1:i + 4])
                i += 4

                if_block = []
                else_block = []
                in_else = False

                while tokens[i][1] != "wis":
                    if tokens[i][1] == "ari beli":
                        in_else = True
                        i += 1
                        continue

                    if in_else:
                        else_block.append(tokens[i])
                    else:
                        if_block.append(tokens[i])

                    i += 1

                i += 1  # skip wis

                self.run(if_block if cond else else_block)
                continue

            # ==================
            # END BLOCK
            # ==================
            if v == "wis":
                i += 1
                continue

            # ==================
            # UNKNOWN TOKEN
            # ==================
            i += 1
