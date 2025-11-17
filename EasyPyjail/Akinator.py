#!/usr/bin/env python3
import re

print("Flag is located at /flag.txt")
print()
print("=" * 50)
print("    :-{  Chobik Lobik  }-:")
print("=" * 50)
print("Wsh ma ttlob, bin yedik!")
print("=" * 50)


blacklist = ["os", "open", "exec", "eval", "compile", "subprocess", "flag", "txt", "cat", "ls", "dir", "sh", "bin"]

while True:
    try:
        user_inp = input("\n  Hat wsh 7ab > ").strip()

        if user_inp.lower() in ["exit", "quit", "bye"]:
            print(" Ab9a mtfkerni")
            break
        
        if not user_inp:
            continue
        
        violated = False
        for bad_word in blacklist:
            if bad_word in user_inp.lower():
                print(" Aaaaa Hadik Man3ref!  xD")
                violated = True
                break

        if violated:
            continue

        if not re.match(r'^[0-9+\-*/(). _\'\":=!<>\[\]{}@#$%^&|~`?\\a-zA-Z]+$', user_inp):
            print(" :( Character Manfhmouch")
            continue

        # The vulnerability
        output = eval(user_inp)
        print(f" Output: {output}")
        
    except KeyboardInterrupt:
        print("\n\n Bye Bye!")
        break
    except EOFError:
        print("\n\n Bye Bye!")
        break
    except Exception as e:
        print(f" Error: {e}")

