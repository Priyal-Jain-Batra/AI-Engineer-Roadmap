class APIError(Exception):
    """Exception raised for errors encountered during API operations."""
    
    def __init__(self, message, status_code):
        # Pass the main error message to the parent Exception class
        super().__init__(message)
        # Store custom attributes
        self.status_code = status_code

# Usage
try:
    raise APIError("Unauthorized access detected", 401)
except APIError as error:
    print(f"Error Message: {error}")
    print(f"HTTP Status Code: {error.status_code}")
