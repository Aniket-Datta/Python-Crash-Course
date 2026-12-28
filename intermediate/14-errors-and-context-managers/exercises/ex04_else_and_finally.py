# else runs only without an error, finally runs every time
for text in ["42", "hello"]:
    print(f"Trying {text!r}")   # !r shows the quotes
    try:
        number = int(text)
    except ValueError:
        print("  except: not a number")
    else:
        print("  else: got", number)
    finally:
        print("  finally: done")
