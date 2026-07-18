import os

# NEW SAST finding: eval on untrusted input (code injection)
def run_expr(user_expr):
    return eval(user_expr)

# NEW SAST finding: insecure deserialization
import pickle
def load_data(raw):
    return pickle.loads(raw)
