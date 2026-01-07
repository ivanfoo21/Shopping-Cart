
# Define section dictionaries
drinks = {
    'N32': ['Neo’s Green Tea', 3.00],
    'M13': ['Melo Chocolate Malt Drink', 2.85],
    'V76': ['very-Fair Full Cream Milk', 3.50],
    'N14': ['Nirigold UHT Milk', 4.15]
}
# Define section dictionaries
drinks = {
    'Neo’s Green Tea': ['N32', 3.00],
    'Melo Chocolate Malt Drink': ['M13', 2.85],
    'very-Fair Full Cream Milk': ['V76', 3.50],
    'Nirigold UHT Milk': ['N14',  4.15]
}

beer = {
    'Lion (24 x 320 ml)': ['L11',  52.00],
    'Panda (24 x 320 ml)': ['P21', 78.00],
    'Axe (24 x 320 ml)': ['A54',  58.00],
    'Henekan (24 x 320 ml)': ['H91', 68.00]
}

frozen = {
    'Edker Ristorante Pizza 355g': ['E11', 6.95],
    'Fazzler Frozen Soup 500g': ['F43', 5.15],
    'CP Frozen Ready Meal': ['CP31', 4.12],
    'Duitoni Cheese 270g': ['D72', 5.60]
}

household = {
    'FP Facial Tissues': ['FP76', 9.50],
    'FP Premium Kitchen Towel': ['FP32', 5.85],
    'Klinex Toilet Tissue Rolls': ['K22', 7.50],
    'Danny Softener': ['D14', 9.85]
}

snacks = {
    'Singshort Seaweed': ['SS93', 3.10],
    'Mei Crab Cracker': ['MC14', 2.05],
    'Reo Pokemon Cookie': ['R35', 4.80],
    'Huat Seng Crackers': ['HS11', 3.55]
}
key_width = 25
code_width = 10
price_width = 5
quantity_width = 10


def menu(dictionary_section):
    # Prompt the user to enter a product code

    # Check if the entered product code exists in the dictionary
    # dictionarys loop in KEY, VALUE
    # #headers
    print(f"{'Item':<{key_width}}{'Code':^{code_width}}{'Price':>{price_width}}")
    for key, items in dictionary_section.items():
        print(f' {key:<{key_width}}{items[0]:^{code_width}}{items[1]:>{price_width}}')



def category_list():
            print('')
            item_width = 15
            sections_width = 5
            sections = ('Drinks', 'Beer', 'Frozen', 'Household', 'Snacks')
            print(f"{'':<{item_width}}{'Options':>{sections_width}}")

            for i in range(len(sections)):
                print(f'{sections[i]:<{item_width}}{i + 1:^{sections_width}}')

def user_input_category():
    while True:
        x = input("Enter option:")  # Taking input as a string

        if x in ['1', '2', '3', '4', '5']:  # Check if input is one of the valid options
            return int(x)  # Convert x to an integer and return

# User input function
def addedtocart(cart, productcode, quantity,dictionary_section):

    productName = None
    for key, items in dictionary_section.items():
        if items[0] == productcode:
            productName = key
            price=items[1]

            break

    if productName:
            cart.append((productName,productcode,quantity,price))
            print(f'{productName} * {quantity} has been added to cart')
    else:
            print(f'Product with code "{productcode}" not found.')

def displaycart(cart):


    if not cart:
        print("cart is empty")
    else:


        print(f"{'Item':<{key_width}}{'Code':^{code_width}}{'Quantity':^{quantity_width}}{'Price(each)':>10}{'Total':>10}")

        for i in cart:
            mini_total= i[2]*i[3]
            print(f'{i[0]:<{key_width}}{i[1]:^{code_width}}{i[2]:^{quantity_width}}${i[3]:>{price_width}}{mini_total:>10}')






def remove(cart):
    # now accessing elements in a list,which is the cart. simply access using index
    if quantity_width >=0:
        ask_remove=input('remove item? (y/n):').upper()
        if ask_remove == 'Y':
            item_to_remove=input('enter itemcode to remove:').upper()
            remove_quantity = int(input('enter quantity to remove:'))

            for item in cart:
                if item[1]==item_to_remove:
                    if item[2]>remove_quantity:   #check if item quantity is more than remove quantity
                        new_quantity=item[2]-remove_quantity
                        cart[cart.index(item)]=(item[0],item[1],new_quantity,item[3])
                        print(f'adjusted item quantity to {new_quantity}! ')

                    elif item[2]==remove_quantity:
                        cart.remove(item)
                        print(f'Removed {item[0]} from the cart.')
                        break
                else:
                    print('quantity to remove exceeds quantity')

        elif ask_remove=='N':
                    print()
    #else:
        #try:
           # yee=input('exit(input any key)').upper
            #    mainStart()

def payment_method():
    print(f'{'*' * 20} payment method {'*' * 20}')
    payment_methods=['DBS Credit Card ','PayNow']
    for i in range(len(payment_methods)):
        print(f'{i + 1:<{5}} {payment_methods[i]:<{10}}')

    select = int(input('Select payment method:'))
    for select in range(1,2):
        if select == 1:
            input('Please Enter Card Number:')
            input('Please Enter CVV:')
            input('Please Enter Date Of Expiry (MM/YY)')
            print('Thank You For Shopping With Us')
        elif select == 2:
            input('Please Enter Your Name(According To Paynow/Paylah):')
            print(f'Please pay {print('totalprice')} to UEN 236177829F')
    paid = input('Press any key after payment')
    if paid is True:
        print('Thank You For Shopping With Us')
        exit(0)



def checkout(cart):
    totalprice=0
    #total variable
    for i in cart:
        totalprice += i[2] * i[3]


    print(f'{'*'*30} Bill Statement {'*'*30}')

    displaycart(cart)

    if not cart:
            print('*'*40)
            mainStart()

    discount_dictionary={
        'seniors':[10,'SEN'],
        'members':[8,'MEM'],
        'NS men':[5,'NS']
    }
    print(f'{'*' * 20} Discount(if any) {'*' * 20}')

    #discount table
    print(f"{'Types of discount':<{key_width}}{'Discount':>{code_width}}{'Code':>{price_width}}")

    for key,items in discount_dictionary.items():
        print(f'{key:<{key_width}}{items[0]:^{code_width}}%{items[1]:>{price_width}}')



    #ask user to enter if they have any discount
    discount_input=input('are you eligible for any  of the following discounts privilleges?(y/n):').upper()


    if discount_input=='N':

        print(f'{'*' * 20} Final bill {'*' * 20}')

        #subtotal
        print(f'\nsub total(GST inclusive):${totalprice:.2f}')

        # display discount amount

        print(f'discount:$0')

        # display gst amount
        GST = totalprice * 0.09
        print(f'GST:${GST:.2f}')

        # total
        print(f'Final amount payable: ${totalprice:.2f}')

        #ask user to enter payment method
        payment_method()



    elif discount_input =='Y':
            discount_input_type= input('enter discount code:').upper()

            for key, items in discount_dictionary.items():
                if discount_input_type==items[1]:
                    print('discount added!')

                    print(f'{'*' * 20} Final bill {'*' * 20}')
                    # subtotal
                    print(f'\nsub total(GST inclusive):${totalprice:.2f}')

                    #display discount amount

                    discount=totalprice*(items[0]/100)
                    print(f'discount:${discount:.2f}')

                    #display gst amount
                    GST=totalprice*0.09
                    print(f'GST:${GST:.2f}')

                    #total after discount
                    total_after_discount= totalprice-((items[0]/100)*totalprice)
                    print(f'Final amount payable: ${total_after_discount:.2f}')

            payment_method()
    else:
                    print('invalid discount type. directing you back to options list...')






# Option list function
def optionlist():
    item_width = 15
    option_width = 5
    options = ('Section List', 'View Cart', 'Checkout')

    # Print headers
    print(f"{'':<{item_width}}{'Options':>{option_width}}")

    # Print items and options
    for i in range(len(options)):
        print(f'{options[i]:<{item_width}}{i + 1:^{option_width}}')

# Main function to start program
def mainStart():
    print("Welcome to Cluckin Bell")

    cart = []  # Initialize cart as an empty list

    while True:
        optionlist()

        option = user_input_category()

        if option == 1:

            category_list()

            category_choice = input('Enter category option:')

            if category_choice == '1':
                menu(drinks)  # Display menu for the selected section
                dictionary_section = drinks
            elif category_choice == '2':
                menu(beer)
                dictionary_section = beer
            elif category_choice == '3':
                menu(frozen)
                dictionary_section = frozen
            elif category_choice == '4':
                menu(household)
                dictionary_section = household
            elif category_choice == '5':
                menu(snacks)
                dictionary_section = snacks



            productcode = input('Enter product code(in captital):')
            quantity = int(input('Enter item quantity:'))
            addedtocart(cart, productcode, quantity, dictionary_section)

        elif option == 2:
                displaycart(cart)
                if len(cart)>0:
                    remove(cart)
                else:
                    print()

        elif option == 3:
            checkout(cart)
        elif option ==4:
            print(cart)


# Start the program
mainStart()