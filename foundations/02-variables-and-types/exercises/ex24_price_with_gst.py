# round(value, 2) keeps 2 decimal places
price = 249.50
gst = price * 18 / 100
total = price + gst

print(f"Price: Rs {price}")
print(f"GST (18%): Rs {round(gst, 2)}")
print(f"Total: Rs {round(total, 2)}")
