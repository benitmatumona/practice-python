# final_assessment.py
# Complete the following functions to make all tests pass


def sales_report_generator(sales_data):
    """
    Generate sales report aggregating revenue and units by product.
    
    Args:
        sales_data: List of dicts with keys: product, price, quantity
        
    Returns:
        dict: Keys are products, values are dicts with total_revenue and units_sold
        
    Raises:
        KeyError: If required keys are missing
        ValueError: If price or quantity is negative
    """
    new_dict = {
        data["product"]: {"total_revenue": 0, "units_sold": 0} for data in sales_data 
        }
    for product, info in new_dict.items():
        for data in sales_data:
            if data["price"] < 0:
                raise ValueError
            elif data["product"] == product:
                info["total_revenue"] += data["price"] * data["quantity"]
                info["units_sold"] += data["quantity"]
    return new_dict

# print(sales_report_generator([
#             {"product": "Laptop", "price": 1000, "quantity": 2},
#             {"product": "Mouse", "price": 25, "quantity": 5},
#             {"product": "Laptop", "price": 1000, "quantity": 1}
#         ]))

def temperature_analyzer(temperatures, threshold):

    """
    Analyze temperature readings against a threshold.
    
    Args:
        temperatures: List of temperature readings
        threshold: Minimum acceptable temperature
        
    Prints:
        - "No temperature data" if empty
        - "All temperatures above threshold" if all >= threshold
        - "Warning: X readings below Y" otherwise
        - "Average: X" (always, formatted to 2 decimals)
    """
    above_threshold = [temp for temp in temperatures if temp >= threshold]
    below_threshold = [temp for temp in temperatures if temp < threshold]
    if not temperatures:
        print(f"No temperature data")
    elif len(above_threshold) == len(temperatures):
        print("All temperatures above threshold")
        print(f"Average: {sum(temperatures)/len(temperatures):.2f}")
    else:
        print(f"Warning: {len([i for i in temperatures if i < threshold])} readings below {threshold}")
        print(f"Average: {sum(temperatures)/len(temperatures):.2f}")
print(temperature_analyzer([10, 12, 8], 20))


def password_validator_with_retry(max_attempts):
    """
    Validate password with limited retry attempts.
    
    Args:
        max_attempts: Maximum number of attempts allowed
        
    Behavior:
        - Prompt "Enter password:" for each attempt
        - Valid password requires: 8+ chars, upper, lower, digit, special (!@#$%^&*)
        - Print "Invalid password. Try again." for invalid
        - Print "Password accepted!" when valid
        - Print "Maximum attempts reached. Account locked." if exhausted
    """
    count = 1
    while True:
        user_input = input("Enter password:")
        conditions = [len(user_input) >= 8,
                      any(i.isupper() for i in user_input),
                      any(i.islower() for i in user_input),
                      any(i.isdigit() for i in user_input),
                      any(i in "!@#$%^&*" for i in user_input)]
        if all(condition for condition in conditions):
            print("Password accepted!")
            return
        elif count == max_attempts:
            print("Maximum attempts reached. Account locked.")
            return
        else:
            print("Invalid password. Try again.")
            count += 1

# password_validator_with_retry(3)

def student_grade_processor(students):
    """
    Categorize students by passing/failing status with averages.
    
    Args:
        students: List of dicts with keys: name, grades (list)
        
    Returns:
        dict: Keys "passing" and "failing", values are lists of dicts with name and average
        
    Raises:
        KeyError: If required keys missing
        ValueError: If grades list is empty
    """
    result = {"passing": [], "failing": []}
    if any(student["grades"] == [] for student in students):
        raise ValueError
    for student in students:
        name = student["name"]
        grades = student["grades"]
        average = sum(grades)/len(grades)
        if average >= 60:
            result["passing"].append({"name": student["name"], "average": average })
        else:
            result["failing"].append(student)
    return result      
print(student_grade_processor([]))


def transaction_batcher(transactions, batch_size):
    """
    Split transactions into batches of specified size.
    
    Args:
        transactions: List of transactions
        batch_size: Number of transactions per batch
        
    Returns:
        list: List of batches (each batch is a list)
        
    Raises:
        ValueError: If batch_size < 1
    """


def network_graph_analyzer(network: dict[str, list[str]]):
    """
    Analyze network connectivity statistics.
    
    Args:
        network: Dict where keys are nodes, values are lists of connected nodes
        
    Returns:
        dict: Keys are total_connections, most_connected, isolated_nodes
    """
    


def sum_of_digits(n):
    """
    Calculate sum of digits using RECURSION.
    
    IMPORTANT: You MUST use recursion. Iterative solutions will fail tests.
    
    Args:
        n: A non-negative integer
        
    Returns:
        int: Sum of all digits
        
    Raises:
        ValueError: If n is negative or not an integer
    """


def data_pipeline_processor(raw_data, transformations):
    """
    Apply sequence of transformations to data.
    
    Args:
        raw_data: List of numbers
        transformations: List of transformation names
        
    Available transformations:
        - "double": multiply by 2
        - "add_ten": add 10
        - "filter_even": keep only even numbers
        - "square": square each number
        
    Returns:
        list: Transformed data
        
    Raises:
        ValueError: For unknown transformations
    """


def leaderboard_ranker(scores):
    """
    Rank players by score with proper tie handling.
    
    Args:
        scores: List of tuples (player_name, score)
        
    Returns:
        list: List of tuples (player_name, score, rank) sorted by score descending
        
    Raises:
        ValueError: If tuple doesn't have exactly 2 elements
    """


def smart_cache_system(capacity):
    """
    Create an LRU (Least Recently Used) cache system.
    
    IMPORTANT: You MUST implement this using a class.
    
    Args:
        capacity: Maximum number of items in cache
        
    Returns:
        Cache object with methods:
            - put(key, value): Add/update item
            - get(key): Retrieve item (returns None if not found)
        
    Raises:
        ValueError: If capacity < 1
        
    LRU Behavior:
        - When full, evict least recently used item
        - get() and put() mark items as recently used
    """
    # TODO: Implement this using a class
    # Hint: Use OrderedDict or track access order manually
    
    class LRUCache:
        def __init__(self, capacity):
            # TODO: Initialize cache
            pass
        
        def get(self, key):
            # TODO: Get value and mark as recently used
            pass
        
        def put(self, key, value):
            # TODO: Add/update value, evict if necessary
            pass
    