"""Trie 前缀树：词汇检索、前缀提示与敏感词匹配。"""


class TrieNode:
    __slots__ = ('children', 'is_end', 'value')

    def __init__(self):
        self.children = {}
        self.is_end = False
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, value=None):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True
        node.value = value

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def suggest(self, prefix, limit=10):
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def dfs(cur, path):
            if len(results) >= limit:
                return
            if cur.is_end:
                results.append(''.join(path))
            for ch, child in cur.children.items():
                dfs(child, path + [ch])

        dfs(node, list(prefix))
        return results

    def contains_sensitive(self, text):
        """返回文本中命中的敏感词列表。"""
        hits = []
        for i in range(len(text)):
            node = self.root
            j = i
            while j < len(text) and text[j] in node.children:
                node = node.children[text[j]]
                if node.is_end:
                    hits.append(text[i:j + 1])
                j += 1
        return hits

    def _walk(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
