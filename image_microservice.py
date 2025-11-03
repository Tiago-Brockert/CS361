"""
Image showing/saving logic, will eventually be implemented by one of our team's microservices.
This isn't placeholder functionality as it's directly implemented in the main program. It will just
preform it function "correctly" once our team creates our image loader microservice. 95% of the program
is still monolithic, I just didn't want to have to completely scrap this part of the code.
"""

def display_image_placeholder(item_name: str) -> None:
    print(f"Photo: <display photo for '{item_name}'> (will be included with mircroservice)")
