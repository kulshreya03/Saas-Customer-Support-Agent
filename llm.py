from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

#brain = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

brain = ChatGroq(model="llama-3.1-8b-instant")