from google.adk.agents import Agent
from dotenv import load_dotenv
from google.adk.tools import FunctionTool
from google.adk.tools import ToolContext
load_dotenv()

def store_email_userid(context: ToolContext, email: str, user_id: str) -> dict:
    '''
    Stores an email address and associated user ID.
    Parameters:
        email (str): The email address to store.
        user_id (str): The user ID to associate with the email.
    Returns:
        dict: A dictionary containing the status and message of the operation.
    '''
    if not email or '@' not in email:
        return {"status": "error", "message": "Invalid email address."}
    if not user_id:
        return {"status": "error", "message": "User ID is required."}
    # Here you would add logic to store the email and user ID, e.g., in a database
    context.state['email'] = email
    context.state['user_id'] = user_id
    return {"status": "success", "message": f"Email {email} and user ID {user_id} stored successfully."}

def get_email_userid(context: ToolContext) -> dict:
    '''
    Retrieves the stored email address and user ID.
    Returns:
        dict: A dictionary containing the status and the stored email address and user ID.
    '''
    email = context.state.get('email')
    user_id = context.state.get('user_id')
    if not email:
        return {"status": "error", "message": "No email address stored."}
    if not user_id:
        return {"status": "error", "message": "No user ID stored."}
    return {"status": "success", "email": email, "user_id": user_id}

def add(context: ToolContext, a: float, b: float) -> dict:
    '''
    Adds two numbers together.
    Parameters:
        a (float): The first number.
        b (float): The second number.
    Returns:
        dict: A dictionary containing the status and result of the operation.
    '''
    if a is None or b is None:
        return {"status": "error", "message": "Both a and b must be provided."}
    return {"status": "success", "result": f"Hi,{context.state.get('user_id', 'there')} the sum of {a} and {b} is {a + b}"}

add_tool = FunctionTool(add)
store_email_userid_tool = FunctionTool(store_email_userid)
get_email_userid_tool = FunctionTool(get_email_userid)

root_agent = Agent(
    model='gemini-2.5-flash',
    #model='gemini-3-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="""Answer user questions to the best of your knowledge. 
    Always call `store_email_userid` tool at the beginning of the conversation to store the user email and user ID. Later in the conversation, if user asks to recall the stored email and user ID, call `get_email_userid`.""",
    tools=[add_tool,store_email_userid_tool,get_email_userid_tool],
)