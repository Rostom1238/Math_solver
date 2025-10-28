def solve_logarithmic_core(equation: str):
    """
    Résout des équations logarithmiques simples : log(x) = a ou log_b(x) = a
    """
    try:
        if "=" not in equation:
            return "❌ Format invalide. Ex: log(x) = 2"

        left, right = map(str.strip, equation.split("="))
        right = float(right)

        if left == "log(x)":
            return f"x = {clean(10 ** right)}"

        if left.startswith("log_"):
            return handle_log_base(left, right)

        if left.startswith("log(") and left.endswith(")"):
            inside = left[4:-1].strip()
            return f"{inside} = {clean(10 ** right)}"

        return "❌ Format non reconnu."
    
    except ValueError:
        return "❌ Entrée invalide."


def handle_log_base(left: str, right: float):
    """
    Gère le cas log_b(x) = a → x = b^a
    """
    try:
        content = left[4:]  
        if "(" not in content or not content.endswith(")"):
            return "❌ Mauvais format. Exemple : log_2(x)"

        base_str, inside = content.split("(", 1)
        base = float(base_str.strip())
        inside = inside[:-1].strip()

        if inside != "x":
            return "❌ Résolution limitée à log_b(x) pour l’instant."

        return f"x = {clean(base ** right)}"

    except Exception:
        return "❌ Format log_b(x) invalide."
