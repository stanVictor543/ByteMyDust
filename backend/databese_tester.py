import chromadb

# Exact dezelfde instellingen als in je database.py
DB_PATH = "./DB_kjell/database" 
COLLECTION_NAME = "txt_collection" 

print("Verbinden met ChromaDB...")
client = chromadb.PersistentClient(path=DB_PATH)

try:
    # Haal de collectie op
    collection = client.get_collection(name=COLLECTION_NAME)
    
    # 1. Kijk hoeveel documenten erin zitten
    count = collection.count()
    print(f"\n✅ Aantal opgeslagen chunks in '{COLLECTION_NAME}': {count}")
    
    # 2. Laat een voorproefje zien van de data
    if count > 0:
        print("\n--- Voorproefje van de eerste 2 documenten ---")
        peek_data = collection.peek(2)
        
        # Check of er daadwerkelijk tekst ('documents') in zit
        if peek_data and 'documents' in peek_data and peek_data['documents']:
            for i, doc in enumerate(peek_data['documents']):
                print(f"\nDocument {i+1}:")
                print(f"{doc[:200]}..." if len(doc) > 200 else doc) # Print max 200 tekens
        else:
            print("Er zitten wel items in, maar de tekst ('documents') is leeg!")
            
except Exception as e:
    print(f"\n❌ Fout bij het openen van de collectie: {e}")
    print("Misschien is de collectie helemaal nog niet aangemaakt?")
