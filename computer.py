import sys

def get_equation():
    if len(sys.argv) > 1:
        return sys.argv[1]
    else:
        return input()

def is_valid_equation(equation):
    allowed = set("0123456789X^+-*=. ")

    for char in equation:
        if char not in allowed:
            return False
    
    return True

def split_terms(s):
    s = s.replace("-", "+-")
    parts = [p.strip() for p in s.split("+") if p.strip()]
    return parts

def fmt(x):
    return f"{x:.6f}"

def simplyfy_equation(left_parsed, right_parsed):
    left_grouped = {}
    right_grouped = {}

    for exp, coef in left_parsed:
        left_grouped[exp] = left_grouped.get(exp, 0.0) + coef

    for exp, coef in right_parsed:
        right_grouped[exp] = right_grouped.get(exp, 0.0) + coef

    reduced = {}
    all_exps = set(left_grouped) | set(right_grouped)
    for exp in all_exps:
        reduced[exp] = left_grouped.get(exp, 0.0) - right_grouped.get(exp, 0.0)

    return reduced

def main():
    equation = get_equation()
    if not is_valid_equation(equation):
        print("Error: invalid equation.")
        return
    
    left, right = equation.split("=")
    left_terms = split_terms(left)
    right_terms = split_terms(right)

    left_parsed = []
    for term in left_terms:
        if "*" in term:
            coef_part, xpart = [t.strip() for t in term.split("*")]
            coef = float(coef_part.replace(" ", ""))
            exp = int(xpart.split("^")[1].strip())
        else:
            coef = float(term.strip())
            exp = 0
        left_parsed.append((exp, coef))

    right_parsed = []
    for term in right_terms:
        if "*" in term:
            coef_part, xpart = [t.strip() for t in term.split("*")]
            coef = float(coef_part.replace(" ", ""))
            exp = int(xpart.split("^")[1].strip())
        else:
            coef = float(term.strip())
            exp = 0
        right_parsed.append((exp, coef))

    reduced = simplyfy_equation(left_parsed, right_parsed)

    exps = sorted(reduced.keys())
    parts = []
    for e in exps:
        coef = reduced[e]
        if coef < 0:
            parts.append(f"- {abs(coef)} * X^{e}")
        else:
            parts.append(f"+ {coef} * X^{e}")
    reduced_form = " ".join(parts).lstrip("+ ").strip() + " = 0"
    print("Reduced form:", reduced_form)

    nonzero = [e for e in exps if reduced[e] != 0]
    deg = max(nonzero) if nonzero else 0
    print("Polynomial degree:", deg)

    a = reduced.get(2, 0.0)
    b = reduced.get(1, 0.0)
    c = reduced.get(0, 0.0)

    if deg > 2:
        print("The polynomial degree is strictly greater than 2, I can't solve.")
    elif deg == 0:
        if c == 0:
            print("Any real number is a solution.")
        else:
            print("No solution.")
    elif deg == 1:
        print("The solution is:")
        print(fmt(-c / b))
    else:
        disc = b*b - 4*a*c
        if disc > 0:
            print("Discriminant is strictly positive, the two solutions are:")
            print(fmt((-b + disc**0.5) / (2*a)))
            print(fmt((-b - disc**0.5) / (2*a)))
        elif disc == 0:
            print("Discriminant is zero, the solution is:")
            print(fmt(-b / (2*a)))
        else:
            print("Discriminant is strictly negative, the two complex solutions are:")
            real = -b / (2*a)
            imag = (abs(-disc)**0.5) / (2*a)
            imag = abs(imag)
            print(f"{fmt(real)} + {fmt(imag)}i")
            print(f"{fmt(real)} - {fmt(imag)}i")



if __name__ == "__main__":
    main()
