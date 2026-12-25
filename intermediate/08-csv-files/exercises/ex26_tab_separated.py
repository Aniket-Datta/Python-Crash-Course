# "\t" is the tab character; the writer can use it as the separator
import csv
import io

data = io.StringIO("name,city\nAsha,Kolkata\nRavi,Delhi\n")
output = io.StringIO()

writer = csv.writer(output, delimiter="\t")
writer.writerows(csv.reader(data))   # copy every row across

print(output.getvalue())
