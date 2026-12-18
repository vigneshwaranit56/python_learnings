def cap_text(text):
    result = " ".join(word[:1].upper() + word[1:] for word in text.split())
    return result
# "Monty Python's Flying Circus" 
