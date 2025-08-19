# Question 1 
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Question: 2 calculate_discount

original_price = (input("original price:"))
discount_percentage = (input("discount percentage:"))
final_price = calculate_discount(original_price, discount_percentage)
print(f"The final price is: {final_price:2f}")
