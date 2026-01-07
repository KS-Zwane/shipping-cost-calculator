
# Function to calculate shipping cost based on weight and rate per unit
def shipping_cost(weight, rate=5):
  """Calculate shipping cost based on weight and rate per unit."""

  # Validate weight to prevent negative values
  if weight < 0:
      raise ValueError("Weight cannot be negative.")

  # Calculate and return the shipping cost
  return weight * rate


# Run the program only when this file is executed directly
if __name__ == "__main__":
  try:
      # Take weight as input (float allows decimals like 2.5)
      weight = float(input("Enter package weight: ").strip())

      # Call the function to get the cost
      cost = shipping_cost(weight)

      # Display the result
      print(f"Shipping cost: {cost}")

  except ValueError:
      # Handle invalid input (non-numeric or negative)
      print("Invalid input. Please enter a valid numeric weight (0 or higher).")
