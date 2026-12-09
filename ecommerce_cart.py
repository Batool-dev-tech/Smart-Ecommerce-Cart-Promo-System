#Smart E-Commerce Cart & Promo Discount System

valid_coupons = ("SAVE10", "VIP20", "FREESHIP")
print("Total Coupons:", len(valid_coupons))
print("VIP20 Position:", valid_coupons.index("VIP20"))
print("SAVE10 Count:", valid_coupons.count("SAVE10"))

full_name = input("Full Name : ").strip().upper()

print("NOTE: Phone Number should be of 11 digits.")
tel = input("Phone Number : ").strip()

if(len(tel) == 11) and (tel.isdigit()):
    promo_code = input("Promo Code : ").strip().upper()
    
    customer_track = full_name[0:2] + "-" + tel[7:]
    print("Customer Tracking Code : ", customer_track)

    cart_prices = []
    print("NOTE: Price should be in PKR")
    price1 = float(input("Product Price 1 : "))
    price2 = float(input("Product Price 2 : "))
    price3 = float(input("Product Price 3 : "))
    
    cart_prices.append(price1)
    cart_prices.append(price2)
    cart_prices.append(price3)
    cart_prices.sort()
    print("Sorted Prices:", cart_prices)

    lowest = cart_prices[0]
    highest = cart_prices[2]
    print("Highest Price : ", highest)
    print("Lowest Price : ", lowest)

    cart_items = ["Laptop bag", "Wireless Mouse", "USB Hub"]
    cart_items.sort(reverse=True)
    print("Cart Items (Z-A):", cart_items)

    subtotal = price1 + price2 + price3
    sales_tax = subtotal * 0.05
    gross_amount = subtotal + sales_tax
    print("Subtotal:", subtotal)
    print("Sales Tax (5%):", sales_tax)
    print("Gross Amount : ", gross_amount)

    discount = 0
    net_amount = gross_amount

    if(promo_code in valid_coupons):
        if(promo_code == "SAVE10"):
            discount = gross_amount * 0.10
            net_amount = gross_amount - discount
            print("SAVE10 Applied! Discount:", discount)
        elif(promo_code == "VIP20"):
            if(subtotal >= 5000):
                discount = gross_amount * 0.20
                net_amount = gross_amount - discount
                print("VIP20 Applied! Discount:", discount)
            else:
                print("VIP20 requires a minimum subtotal of 5000.")
        elif(promo_code == "FREESHIP"):
            if(gross_amount >=1000):
                discount = 250
                net_amount = gross_amount - discount
                print("FREESHIP Applied! Delivery Discount: 250")
            else:
                print("FREESHIP requires minimum gross amount of 1000.")
    else:
        print("Invalid Coupon! No discount applied.")

    print("Net Amount to Pay : ", net_amount)

else:
    print("Invalid Phone Number! Must be 11 digits.")
