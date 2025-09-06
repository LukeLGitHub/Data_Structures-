from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
print (products)



# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)
    response = input("Do you want to add another preference? (Y/N): ").upper()
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences = set(customer_preferences)


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []

for product in products:
    new_product = product.copy()
    new_product["tags"] = set(product["tags"])
    converted_products.append(new_product)



# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags & customer_tags)
    




# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    results = []

    for product in products:
        match_count = count_matches(product["tags"], customer_tags)
        results.append((product["name"], match_count))
    
    results.sort(key=lambda x: x[1], reverse=True)

    return results
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    



# TODO: Step 7 - Call your function and print the results
recommendations = recommend_products(converted_products, customer_preferences)

print("Recommended Products")
for product_name, match_count in recommendations:
    print(f"{product_name} (matches: {match_count})")




# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# Lists: to hold products and the results in order.
# Sets: to convert tags to sets for faster comparisons, deleting duplicates, and membership tests.
# Set intersection: fast way to count overlapping tags between product and consumer.
# Loops: to iterate through all products to compute the match counts
# Sorting: to order the recommendations by highest match_count first.
# 2. How might this code change if you had 1000+ products?
# If there were 1000+ products the code should still work, but it might run slower because it has to check every product and then sort all of them.
# If we needed to handle a larger number of products we could: 
# Only show the top results instead of sorting everything.
# Use a database if the product list becomes too large.
# Keep using sets because they are already faster for checking matches.