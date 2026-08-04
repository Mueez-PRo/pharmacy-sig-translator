import re
from constants import SIG_CODES

def parse_prescription_shorthand(raw_input_text: str) -> str:
    """
    Main utility to parse raw pharmacy shorthand codes into clear,
    patient-facing directions for bottle labels.
    """
    if not raw_input_text or not raw_input_text.strip():
        return ""
        
    # Clean punctuation characters first
    sanitized = re.sub(r'[.,\/]', ' ', raw_input_text.lower())
    
    # Human-added feature: Smart spacing to split numbers from text (e.g., '2qd' -> '2 qd')
    sanitized = re.sub(r'(\d+)([a-zA-Z]+)', r'\1 \2', sanitized)
    
    # Split text into single word tokens
    tokens = sanitized.split()
    
    output_tokens = []
    for token in tokens:
        # Check against our core dictionary mapping
        if token in SIG_CODES:
            output_tokens.append(SIG_CODES[token])
        else:
            # Fallback for numbers, drug names, or specific brand instructions
            output_tokens.append(token)
            
    # Reconstruct sentence and enforce standard label capitalization rules
    joined_phrase = " ".join(output_tokens)
    clean_spacing = re.sub(r'\s+', ' ', joined_phrase).strip()
    
    return clean_spacing.capitalize()
