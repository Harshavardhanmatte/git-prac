# Lists to store product names and stock levels
product_names = ["Apples", "Bananas", "Oranges", "Pears", "Grapes"]
stock_levels = [20, 50, 15, 5, 8]
recorderlist=[]

minimum_stock = 10  # Minimum stock before reordering
for i in range(len(product_names)):
    if stock_levels[i] >= minimum_stock:
        recorderlist.append(product_names[i])

print(recorderlist)
for product in recorderlist:
    print(f"{product}")


