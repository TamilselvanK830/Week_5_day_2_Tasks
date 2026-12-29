from openai import RateLimitError, AuthenticationError, APIError
import json
orders = {
    "ORD101": {
        "status": "Shipped",
        "delivery_date": "30 December 2026"
    },
    "ORD102": {
        "status": "Processing",
        "delivery_date": "2 January 2027"
    },
    "ORD103": {
        "status": "Delivered",
        "delivery_date": "28 December 2026"
    }
}

customers = {
    "CUST101": {
        "name": "Arun",
        "email": "arun@example.com",
        "city": "Chennai"
    },
    "CUST102": {
        "name": "Priya",
        "email": "priya@example.com",
        "city": "Bangalore"
    }
}

def get_order_status(order_id):
    return orders.get(order_id, {"error": "Order not found"})

def get_customer(customer_id):
    return customers.get(customer_id, {"error": "Customer not found"})

def calculate_discount(amount, percent):
    discount = amount * percent / 100

    return {
        "original_amount": amount,
        "discount_percent": percent,
        "discount_amount": round(discount, 2),
        "final_price": round(amount - discount, 2)
    }

def execute_tool(name, arguments):

    if name == "get_order_status":
        return get_order_status(arguments["order_id"])

    elif name == "get_customer":
        return get_customer(arguments["customer_id"])

    elif name == "calculate_discount":
        return calculate_discount(
            arguments["amount"],
            arguments["percent"]
        )

    return {"error": "Unknown tool"}

test_cases = [
    {
        "question": "What is the status of order ORD101?",
        "tool_calls": [
            {
                "name": "get_order_status",
                "arguments": {"order_id": "ORD101"}
            }
        ]
    },
    {
        "question": "Show customer CUST102 details.",
        "tool_calls": [
            {
                "name": "get_customer",
                "arguments": {"customer_id": "CUST102"}
            }
        ]
    },
    {
        "question": "Calculate 10% discount on 1000.",
        "tool_calls": [
            {
                "name": "calculate_discount",
                "arguments": {
                    "amount": 1000,
                    "percent": 10
                }
            }
        ]
    },
    {
        "question": "Check order ORD103 and customer CUST101.",
        "tool_calls": [
            {
                "name": "get_order_status",
                "arguments": {"order_id": "ORD103"}
            },
            {
                "name": "get_customer",
                "arguments": {"customer_id": "CUST101"}
            }
        ]
    },
    {
        "question": "What is artificial intelligence?",
        "tool_calls": []
    }
]

def run_tool_loop(test_case, max_rounds=5):

    messages = [
        {
            "role": "user",
            "content": test_case["question"]
        }
    ]

    print("\nUSER:", test_case["question"])

    for round_number in range(max_rounds):

        print("\nROUND:", round_number + 1)

        if round_number == 0:
            requested_tools = test_case["tool_calls"]
        else:
            requested_tools = []

        if not requested_tools:
            final_answer = "This question does not require a tool." \
                if not test_case["tool_calls"] else \
                "Tool execution completed successfully."

            messages.append({
                "role": "assistant",
                "content": final_answer
            })

            print("ASSISTANT:", final_answer)
            break

        for call in requested_tools:

            name = call["name"]
            arguments = call["arguments"]

            print("Tool requested:", name, arguments)

            messages.append({
                "role": "assistant",
                "content": f"Request tool: {name}"
            })

            result = execute_tool(name, arguments)

            print("Tool result:", result)

            messages.append({
                "role": "tool",
                "name": name,
                "content": json.dumps(result)
            })

    print("\nFULL CONVERSATION")
    print(json.dumps(messages, indent=4))

    return messages

print("LOCAL TOOL LOOP DEMONSTRATION")
print("No OpenAI API credits used")

for test_number, test_case in enumerate(test_cases, start=1):

    print("\n" + "=" * 60)
    print("TEST QUESTION", test_number)
    print("=" * 60)

    run_tool_loop(test_case, max_rounds=5)
