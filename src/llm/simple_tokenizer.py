import re


class SimpleTokenizer:
    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}
        pass

    def encode(self, text):
        split_pattern = r'([,.:;?_!"()\']|--|\s)'
        preprocessed = re.split(split_pattern, text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # remove spaces before punctuation
        text = re.sub(r'\s+([,.:;?_!"()\'])', r"\1", text)
        return text


class SimpleTokenizerV2:
    """
    SimpleTokenizer, but with unknown and end of text.
    """

    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}
        pass

    def encode(self, text):
        split_pattern = r'([,.:;?_!"()\']|--|\s)'
        preprocessed = re.split(split_pattern, text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]
        preprocessed = [
            item if item in self.str_to_int else "<|unk|>" for item in preprocessed
        ]

        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # remove spaces before punctuation
        text = re.sub(r'\s+([,.:;?_!"()\'])', r"\1", text)
        return text
