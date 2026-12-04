attempts = 4
password = "py123"
while True:
    pw= input("")
    attempts = attempts - 1
    if pw==password:
        print("success")
        break
    elif attempts==0:
        print("acc locked")
        break
    else:
        print("password incorrct",attempts)        