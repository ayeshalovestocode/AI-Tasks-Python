# main.py
# Central entry point for NEXUS AI DIGITAL Project

import os
import subprocess

def run_script(script_name):
    """Run a Python script from this project"""
    try:
        subprocess.run(["python", script_name], check=True)
    except Exception as e:
        print(f"⚠️ Error running {script_name}: {e}")

def menu():
    print("\n===============================")
    print(" 🚀 NEXUS AI DIGITAL - Main Menu")
    print("===============================")
    print("1. Task 1 - Sentiment Analysis")
    print("2. Task 2 - Named Entity Recognition")
    print("3. Task 3 - Vector Embeddings Search")
    print("4. Task 4 - RAG Chatbot")
    print("5. Task 5 - AI Agent with Wikipedia")
    print("6. Task 6 - Market Research Agent")
    print("0. Exit")
    print("===============================")

if __name__ == "__main__":
    while True:
        menu()
        choice = input("Enter task number: ")

        if choice == "1":
            run_script("task1_sentiment.py")
        elif choice == "2":
            run_script("task2_ner.py")
        elif choice == "3":
            run_script("task3_embeddings.py")
        elif choice == "4":
            run_script("task4_rag.py")
        elif choice == "5":
            run_script("task5_agent.py")
        elif choice == "6":
            run_script("task6_market_research.py")
        elif choice == "0":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, please try again.")
