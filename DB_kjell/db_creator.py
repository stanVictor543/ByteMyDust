import chromadb
import os

# 1. Definieer de bestanden die je wilt inlezen
bestanden = ["enw21_verhaltenskoenx_rz_20_07_23.pdf_en.txt", "Verfahrensrichtlinie Korruptions_prävention_Test FH.pdf_en.txt", "Verfahrensrichtlinie Dienstreise_Test FH.pdf_en.txt"]

documenten = []
metadatas = []
ids = []

# 2. Inlezen en 'Chunking' (opdelen in kleinere stukjes)
chunk_id_counter = 1

for bestand in bestanden:
    # Controleer of het bestand bestaat om fouten te voorkomen
    if not os.path.exists(bestand):
        print(f"Let op: {bestand} is niet gevonden.")
        continue
        
    with open(bestand, 'r', encoding='utf-8') as f:
        tekst = f.read()
        
        # Voor de eenvoud splitsen we de tekst hier op lege regels (alinea's)
        # In een echte RAG-app gebruik je vaak geavanceerdere chunking (bijv. via LangChain)
        chunks = tekst.split('\n\n')

        for chunk in chunks:
            # We filteren lege stukjes weg
            if chunk.strip(): 
                documenten.append(chunk.strip())
                # Metadata is handig om later te weten uit welk bestand het antwoord komt
                metadatas.append({"bron": bestand}) 
                ids.append(f"chunk_{chunk_id_counter}")
                chunk_id_counter += 1

print(f"In totaal {len(documenten)} stukjes tekst (chunks) gevonden.")

# 3. ChromaDB instellen
# PersistentClient zorgt ervoor dat de database lokaal op je hardeschijf wordt opgeslagen in een mapje
client = chromadb.PersistentClient(path="./mijn_chroma_db")

# 4. Een collectie aanmaken (dit is vergelijkbaar met een 'tabel' in een normale database)
collectie = client.get_or_create_collection(name="mijn_rag_documenten")

# 5. Documenten toevoegen aan de database
# ChromaDB zet de tekst hier nu zélf automatisch om in 'embeddings' (vectoren)
if documenten:
    collectie.add(
        documents=documenten,
        metadatas=metadatas,
        ids=ids
    )
    print("Succes! De documenten zijn aan de ChromaDB toegevoegd.")
else:
    print("Er zijn geen documenten om toe te voegen.")
