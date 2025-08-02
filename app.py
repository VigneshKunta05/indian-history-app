import gradio as gr
import re

# Indian history data
INDIAN_HISTORY_DATA = {
    "Prehistoric India (Indus Valley)": {
        "period": "c. 3300–1300 BCE",
        "description": "The Indus Valley Civilization was one of the world's first major urban civilizations, with centers at Harappa and Mohenjo-daro. It featured advanced urban planning, baked brick houses, and water management systems.",
        "key_sites": ["Mohenjo-daro", "Harappa", "Dholavira", "Rakhigarhi"],
        "achievements": [
            "Urban planning with grid layouts",
            "Advanced drainage and sanitation systems",
            "Standardized weights and measures",
            "Undeciphered script"
        ]
    },
    "Vedic Period": {
        "period": "c. 1500–500 BCE",
        "description": "The Vedic Period followed the decline of the Indus Valley Civilization. It saw the arrival of Indo-Aryans and the composition of the Vedas, the oldest sacred texts of Hinduism.",
        "key_texts": ["Rigveda", "Samaveda", "Yajurveda", "Atharvaveda"],
        "developments": [
            "Formation of Vedic religion",
            "Development of Sanskrit",
            "Emergence of the caste (varna) system",
            "Early philosophical and ritual traditions"
        ]
    },
    "Mauryan Empire": {
        "period": "c. 322–185 BCE",
        "description": "Founded by Chandragupta Maurya, the Mauryan Empire was the first pan-Indian empire. Under Ashoka, it promoted Buddhism across Asia after the Kalinga War.",
        "rulers": ["Chandragupta Maurya", "Bindusara", "Ashoka the Great"],
        "achievements": [
            "Unification of much of the Indian subcontinent",
            "Promotion of Buddhism and Dhamma",
            "Establishment of administrative systems",
            "Construction of major roads and hospitals"
        ]
    },
    "Classical India (Gupta Empire)": {
        "period": "c. 320–550 CE",
        "description": "The Gupta Empire is known as India's Golden Age, marked by advancements in science, mathematics, art, and literature.",
        "rulers": ["Chandragupta I", "Samudragupta", "Chandragupta II (Vikramaditya)"],
        "achievements": [
            "Development of the decimal system and concept of zero (Aryabhata)",
            "Advancements in astronomy and medicine",
            "Flourishing of Sanskrit literature (Kalidasa)",
            "Progress in metallurgy (Iron Pillar of Delhi)"
        ]
    },
    "Delhi Sultanate": {
        "period": "1206–1526 CE",
        "description": "A series of Turkic and Afghan dynasties ruling from Delhi. It introduced Islamic architecture and Persian culture to India.",
        "dynasties": ["Mamluk", "Khilji", "Tughlaq", "Sayyid", "Lodi"],
        "contributions": [
            "Introduction of Islamic architecture (Qutub Minar)",
            "Development of Indo-Islamic culture",
            "Administrative innovations",
            "Spread of Persian language and literature"
        ]
    },
    "Mughal Empire": {
        "period": "1526–1857 CE",
        "description": "Founded by Babur, the Mughal Empire was one of the largest and richest empires in Indian history, known for its cultural achievements and architectural marvels.",
        "rulers": ["Babur", "Akbar", "Jahangir", "Shah Jahan", "Aurangzeb"],
        "achievements": [
            "Construction of the Taj Mahal, Red Fort, and Jama Masjid",
            "Development of Mughal painting and music",
            "Religious syncretism under Akbar (Din-i Ilahi)",
            "Economic prosperity and global trade"
        ]
    },
    "British Colonial Period": {
        "period": "1757–1947 CE",
        "description": "The period of British rule in India, starting with the Battle of Plassey and ending with Independence and Partition.",
        "key_events": ["Battle of Plassey (1757)", "1857 Rebellion", "Formation of INC (1885)", "Jallianwala Bagh (1919)", "Independence (1947)"],
        "movements": [
            "Non-cooperation Movement",
            "Civil Disobedience Movement",
            "Quit India Movement",
            "Salt March (1930)"
        ]
    },
    "Independent India": {
        "period": "1947–Present",
        "description": "India became a sovereign democratic republic in 1947. It has since developed as the world's largest democracy with rapid economic and technological growth.",
        "milestones": [
            "Adoption of Constitution (1950)",
            "Green Revolution (1960s)",
            "Nuclear test (1974)",
            "Economic liberalization (1991)",
            "Demonetization (2016)",
            "Chandrayaan & Mangalyaan space missions"
        ],
        "leaders": ["Jawaharlal Nehru", "Indira Gandhi", "Rajiv Gandhi", "Atal Bihari Vajpayee", "Narendra Modi"]
    }
}

# Helper: Search functionality
def search_history(query):
    query = query.lower().strip()
    if not query:
        return "Please enter a keyword (e.g., Ashoka, Taj Mahal, Gupta, etc.)."
    
    results = []
    for title, data in INDIAN_HISTORY_DATA.items():
        # Search in title, description, and all list fields
        text_pool = (
            [title, data['description']] +
            data.get('key_sites', []) +
            data.get('key_texts', []) +
            data.get('rulers', []) +
            data.get('dynasties', []) +
            data.get('achievements', []) +
            data.get('developments', []) +
            data.get('contributions', []) +
            data.get('movements', []) +
            data.get('milestones', [])
        )
        if any(query in str(item).lower() for item in text_pool):
            results.append(f"🔹 <strong>{title}</strong> ({data['period']})")
    
    if results:
        return "<br><br>".join(results)
    else:
        return f"No results found for '<strong>{query}</strong>'. Try: Ashoka, Taj Mahal, Vedic, Gupta, Independence, etc."

# Display full details of a selected period
def show_period(period_name):
    data = INDIAN_HISTORY_DATA.get(period_name, {})
    if not data:
        return "Period not found."

    # Build output
    output = f"""
    <h2>{period_name}</h2>
    <p><strong>Period:</strong> {data['period']}</p>
    <p><strong>Description:</strong> {data['description']}</p>
    """
    
    # Add dynamic sections
    field_mapping = {
        'key_sites': 'Key Archaeological Sites',
        'key_texts': 'Sacred Texts',
        'rulers': 'Major Rulers',
        'dynasties': 'Ruling Dynasties',
        'achievements': 'Key Achievements',
        'developments': 'Cultural Developments',
        'contributions': 'Major Contributions',
        'movements': 'Freedom Movements',
        'milestones': 'Modern Milestones',
        'leaders': 'Prominent Leaders'
    }
    
    for key, label in field_mapping.items():
        if key in data and data[key]:
            items = "<br>• ".join(data[key])
            output += f"<p><strong>{label}:</strong><br>• {items}</p>"
    
    return output

# Gradio Interface
with gr.Blocks(title="🇮🇳 Indian History Explorer", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🇮🇳 Indian History Explorer
    Discover the rich and diverse history of India — from the Indus Valley to modern times.
    """)

    with gr.Tabs():
        with gr.Tab("Explore Periods"):
            with gr.Row():
                with gr.Column(scale=1):
                    period_dropdown = gr.Dropdown(
                        choices=list(INDIAN_HISTORY_DATA.keys()),
                        label="Select a Historical Period",
                        value=list(INDIAN_HISTORY_DATA.keys())[0]
                    )
                    submit_btn = gr.Button("Show Details", variant="primary")
                
                with gr.Column(scale=2):
                    output = gr.HTML(label="Details")
            
            submit_btn.click(fn=show_period, inputs=period_dropdown, outputs=output)
        
        with gr.Tab("Search History"):
            search_input = gr.Textbox(label="Search for Rulers, Events, or Terms", placeholder="e.g. Ashoka, Taj Mahal, Gupta, Independence...")
            search_output = gr.HTML(label="Search Results")
            search_btn = gr.Button("Search")
            
            search_btn.click(fn=search_history, inputs=search_input, outputs=search_output)

# Launch the app
if __name__ == "__main__":
    demo.launch(share=True)