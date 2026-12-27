import re
import time
import random
from hoosh import database
class Keyword:
    def __init__(self, name, priority=1):
        self.name = name
        self.priority = priority
        self.decompositions = []
class Decomposition:
    def __init__(self, pattern, remember=False):
        self.pattern = pattern
        self.remember = remember
        self.responses = []
class Eliza:
    def __init__(self, script=None):
        self.greetings = []
        self.farewells = []
        self.quit_words = []
        self.pre_substitutions = {}
        self.post_substitutions = {}
        self.synonyms = {}
        self.keywords = {}
        self.memory = []
        self.load_database(script if script is not None else database.data)
    def load_database(self, script):
        current_keyword = None
        current_decomposition = None
        for line_number, line in enumerate(script.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            if ":" not in line:
                raise ValueError(f"Invalid database line {line_number}")
            tag, content = line.split(":", 1)
            tag = tag.strip().lower()
            content = content.strip()
            parts = content.split()
            if tag == "initial":
                self.greetings.append(content)
            elif tag == "final":
                self.farewells.append(content)
            elif tag == "quit":
                self.quit_words.append(content.lower())
            elif tag == "pre":
                if len(parts) < 2:
                    raise ValueError(f"Invalid pre substitution at line {line_number}")
                self.pre_substitutions[parts[0].lower()] = parts[1:]
            elif tag == "post":
                if len(parts) < 2:
                    raise ValueError(f"Invalid post substitution at line {line_number}")
                self.post_substitutions[parts[0].lower()] = parts[1:]
            elif tag == "synon":
                if len(parts) < 2:
                    raise ValueError(f"Invalid synonym group at line {line_number}")
                self.synonyms[parts[0].lower()] = [
                    word.lower() for word in parts[1:]
                ]
            elif tag == "key":
                if not parts:
                    raise ValueError(f"Missing keyword at line {line_number}")
                name = parts[0].lower()
                priority = int(parts[1]) if len(parts) > 1 else 1
                current_keyword = Keyword(name, priority)
                self.keywords[name] = current_keyword
                current_decomposition = None
            elif tag == "pattern":
                if current_keyword is None:
                    raise ValueError(f"Pattern without keyword at line {line_number}")
                remember = parts[0] == "$"
                if remember:
                    parts = parts[1:]
                current_decomposition = Decomposition(parts, remember)
                current_keyword.decompositions.append(current_decomposition)
            elif tag == "answer":
                if current_decomposition is None:
                    raise ValueError(f"Answer without pattern at line {line_number}")
                current_decomposition.responses.append(parts)
            else:
                raise ValueError(f"Unknown database tag '{tag}' at line {line_number}")
        if "xnone" not in self.keywords:
            raise ValueError("The database must contain an xnone keyword.")
    def substitute(self, words, rules):
        converted = []
        for word in words:
            replacement = rules.get(word.lower())
            if replacement:
                converted.extend(replacement)
            else:
                converted.append(word)
        return converted
    def tokenize(self, text):
        text = re.sub(r"([.,;])", r" \1 ", text)
        return text.split()
    def match_pattern(self, pattern, words):
        captures = []
        def search(pattern_index, word_index):
            if pattern_index == len(pattern):
                return word_index == len(words)
            token = pattern[pattern_index]
            if token == "*":
                for end in range(len(words), word_index - 1, -1):
                    captures.append(words[word_index:end])
                    if search(pattern_index + 1, end):
                        return True
                    captures.pop()
                return False
            if token.startswith("@"):
                group = token[1:].lower()
                if group not in self.synonyms:
                    raise ValueError(f"Unknown synonym group: {group}")
                if word_index >= len(words):
                    return False
                if words[word_index].lower() not in self.synonyms[group]:
                    return False
                captures.append([words[word_index]])
                if search(pattern_index + 1, word_index + 1):
                    return True
                captures.pop()
                return False
            if word_index >= len(words):
                return False
            if token.lower() != words[word_index].lower():
                return False
            return search(pattern_index + 1, word_index + 1)
        if search(0, 0):
            return captures
        return None
    def select_response(self, decomposition):
        if not decomposition.responses:
            raise ValueError(f"Pattern has no answers: {' '.join(decomposition.pattern)}")
        return random.choice(decomposition.responses)
    def build_response(self, answer, captures):
        result = []
        for token in answer:
            if token.startswith("(") and ")" in token:
                closing = token.index(")")
                number = token[1:closing]
                try:
                    capture_index = int(number) - 1
                except ValueError:
                    result.append(token)
                    continue
                if capture_index < 0 or capture_index >= len(captures):
                    raise ValueError(f"Invalid capture reference: {token}")
                captured_words = captures[capture_index]
                cleaned = []
                for word in captured_words:
                    if word in [".", ",", ";"]:
                        break
                    cleaned.append(word)
                result.extend(cleaned)
                remainder = token[closing + 1:]
                if remainder:
                    result.append(remainder)
            else:
                result.append(token)
        return result
    def process_keyword(self, words, keyword, depth=0):
        if depth > 20:
            raise ValueError("Too many nested goto rules.")
        for decomposition in keyword.decompositions:
            captures = self.match_pattern(decomposition.pattern, words)
            if captures is None:
                continue
            captures = [self.substitute(group, self.post_substitutions) for group in captures]
            answer = self.select_response(decomposition)
            if answer and answer[0].lower() == "goto":
                if len(answer) < 2:
                    raise ValueError("A goto answer needs a target keyword.")
                target = answer[1].lower()
                if target not in self.keywords:
                    raise ValueError(f"Unknown goto keyword: {target}")
                return self.process_keyword(words,self.keywords[target],depth + 1)
            response = self.build_response(answer, captures)
            if decomposition.remember:
                self.memory.append(response)
                continue
            return response
        return None
    def respond(self, message):
        if message.strip().lower() in self.quit_words:
            return None
        words = self.tokenize(message)
        if not words:
            return self.fallback_response()
        words = self.substitute(words, self.pre_substitutions)
        found_keywords = []
        for word in words:
            name = word.lower()
            if name in self.keywords:
                found_keywords.append(self.keywords[name])
        found_keywords.sort(key=lambda item: item.priority,reverse=True)
        response = None
        for keyword in found_keywords:
            response = self.process_keyword(words, keyword)
            if response:
                break
        if not response:
            response = self.fallback_response()
        correct_response = " ".join(response)
        modified_response = self.introduce_mistake(correct_response)
        return modified_response, correct_response
    def fallback_response(self):
        if self.memory:
            return self.memory.pop(random.randrange(len(self.memory)))
        fallback = self.keywords["xnone"]
        if not fallback.decompositions:
            raise ValueError("The xnone keyword has no patterns.")
        return self.select_response(fallback.decompositions[0])
    def introduce_mistake(self, response):
        if random.randrange(100) >= 25:
            return response
        positions = [index for index, character in enumerate(response) if character.isalpha()]
        if not positions:
            return response
        index = random.choice(positions)
        original = response[index]
        letters = "abcdefghijklmnopqrstuvwxyz"
        if original.isupper():
            letters = letters.upper()
        alternatives = [letter for letter in letters if letter.lower() != original.lower()]
        replacement = random.choice(alternatives)
        return (response[:index]+ replacement+ response[index + 1:])
    def initial(self):
        return random.choice(self.greetings) if self.greetings else ""
    def final(self):
        return random.choice(self.farewells) if self.farewells else "Goodbye."
def main():
    chatbot = Eliza()
    print(chatbot.initial())
    while True:
        try:
            question = input()
        except (KeyboardInterrupt, EOFError):
            print("\n" + chatbot.final())
            break
        if question.strip().lower() in chatbot.quit_words:
            print(chatbot.final())
            break
        time.sleep(random.uniform(1, 3.9))
        wrong_response, correct_response = chatbot.respond(question)
        if wrong_response == correct_response:
            print( correct_response)
        else:
            print( wrong_response)
            time.sleep(random.uniform(1, 2.9))
            print("Sorry, " + correct_response)
main()