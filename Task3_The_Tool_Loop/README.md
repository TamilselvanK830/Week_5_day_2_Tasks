Task 2 – The Tool Loop
Objective
Understand reusable tool loops using three Python functions.

## Tools Created
1. `get_order_status(order_id)` – Returns order status and delivery date.
2. `get_customer(customer_id)` – Returns customer details.
3. `calculate_discount(amount, percent)` – Calculates discount and final price.

## Tool Loop
1. Receive the user question.
2. Identify the required tool.
3. Execute the Python function.
4. Append the tool result to conversation history.
5. Continue until a final text response is produced.
6. Stop after a maximum of five rounds.

## Test Cases
- Check order ORD101.
- Retrieve customer CUST102.
- Calculate a 10% discount on 1000.
- Check order ORD103 and customer CUST101.
- Answer a general question without using a tool.

## Test Results
All five local demonstration tests completed successfully.

## Bonus Challenge
Vague tool descriptions can cause incorrect tool selection. Specific descriptions explain when a tool should be used and what it returns.

## API Usage
This implementation uses predefined local tool selections and does not make OpenAI API calls. It demonstrates the tool-loop workflow but does not test live LLM tool selection.