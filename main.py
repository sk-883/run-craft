code = "print(2+3)"

def execute(code: str):
    return {"code": code}

if __name__ == "__main__":
    print(execute(code))