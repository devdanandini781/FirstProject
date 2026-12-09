# RUDHRA AI - KNOWLEDGE AGENT

import json
import os
import re

# FILE CONFIGURATION

DOCUMENT_FILE = "knowledge.txt"
STORAGE_FILE = "knowledge.json"

# MODULE 1: DOCUMENT READER

def read_document(file_path):

    try:

        with open(file_path, "r", encoding="utf-8") as file:

            content = file.read()

        print("\nDocument read successfully!")

        return content

    except FileNotFoundError:

        print("Error: Document not found!")

        return ""


# MODULE 2: TEXT PROCESSING

def extract_information(content):

    paragraphs = content.split("\n\n")

    information = []

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if paragraph:

            information.append(paragraph)

    return information


# MODULE 3: KNOWLEDGE STORAGE

def store_knowledge(information):

    knowledge_data = {

        "total_records": len(information),

        "knowledge": information

    }

    with open(STORAGE_FILE, "w", encoding="utf-8") as file:

        json.dump(
            knowledge_data,
            file,
            indent=4
        )

    print("Knowledge stored successfully!")


# MODULE 4: LOAD KNOWLEDGE


def load_knowledge():

    if not os.path.exists(STORAGE_FILE):

        return []

    with open(STORAGE_FILE, "r", encoding="utf-8") as file:

        data = json.load(file)

    return data.get("knowledge", [])


# MODULE 5: INFORMATION RETRIEVAL


def retrieve_information(query):

    knowledge = load_knowledge()

    # Common words to ignore
    stop_words = {
        "is", "the", "a", "an", "what", "who",
        "where", "when", "why", "how", "for",
        "of", "in", "on", "and", "or", "to",
        "it", "this", "that", "are", "was",
        "were", "do", "does", "did", "with"
    }

    # Process user query
    query_words = set(
        re.findall(r'\b\w+\b', query.lower())
    )

    # Remove common words
    query_words = query_words - stop_words

    results = []

    # Search in stored knowledge
    for paragraph in knowledge:

        paragraph_words = set(
            re.findall(r'\b\w+\b', paragraph.lower())
        )

        # Remove common words
        paragraph_words = paragraph_words - stop_words

        # Calculate matching words
        matching_words = query_words.intersection(
            paragraph_words
        )

        score = len(matching_words)

        if score > 0:
            results.append((score, paragraph))

    # Sort results by relevance
    results.sort(key=lambda item: item[0], reverse=True)

    # Return matching information
    return [paragraph for score, paragraph in results]


# MODULE 6: MAIN PROGRAM


def main():

    print("\n================================")
    print("   RUDHRA AI KNOWLEDGE AGENT")
    print("================================")

    # Read document

    content = read_document(DOCUMENT_FILE)

    if not content:

        return

    # Extract information

    information = extract_information(content)

    # Store information

    store_knowledge(information)

    # Search interface

    while True:

        query = input(
            "\nAsk your Knowledge Agent (or type exit): "
        )

        if query.lower() == "exit":

            print("\nKnowledge Agent stopped.")

            break

        results = retrieve_information(query)

        print("\nRetrieved Information:")

        if results:

            for result in results:

                print("\n-", result)

        else:

            print("No relevant information found.")


# PROGRAM EXECUTION

if __name__ == "__main__":

    main()
