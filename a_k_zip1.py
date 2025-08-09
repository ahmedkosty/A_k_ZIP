import random ,zipfile,calendar
from cfonts import render
print(render("a.k.zip",colors=["red","yellow"],align="center"))

T = "_"*60

#print (   P)
name_zip = input("\33[33m~>Enter name file zip:\33[36m ")
pass_zip = int(input("\33[32m~>Enter the length of a password:\33[1;34m "))
print("\033[m~>please wait...")
pas = "abcdefghijklmnopqrstuvwxyz1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def zip(path_zip,pd):
    try:
        with zipfile.ZipFile(path_zip) as z:
            z.extractall(pwd=bytes(pd,"utf-8"))
            P = f"""
\33[39m{T}
\33[39m{T}
||\33[36mPassword:\33[35m[{pd}]\33[39m||\t||\33[32mAHMED~~KOSTY \33[39m||\33[33mPhone:[+249119946989]\33[39m||
||\33[33mTry:\33[31m[{i}]\33[39m     ||\t||\33[1;34m\33[39m||\33[1;36m~>🇸🇩SUDANESE STATE HACKER🇸🇩
Telegram:[@jekocc]\33[39m ||
{T}
{T}


"""

            print(P)
            return True
    except:
        pass

i = 0

while True:
    i += 1
    pasa = "".join(random.choice(pas)for i in range(pass_zip))
    if zip(name_zip,pasa):
        break