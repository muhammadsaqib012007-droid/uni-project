# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Prefix Trie for case-insensitive title autocomplete."""

from typing import Dict, List, Set


class _TrieNode:
    """Single character node holding child links and matching ISBNs."""
    __slots__ = ("children", "isbn_refs")

    def __init__(self) -> None:
        self.children: Dict[str, "_TrieNode"] = {}
        self.isbn_refs: Set[int] = set()


class PrefixTrie:
    """Indexes book titles by character for O(L + k) prefix search."""

    def __init__(self) -> None:
        self._root: _TrieNode = _TrieNode()
        self._word_count: int = 0

    def __len__(self) -> int:
        return self._word_count

    def insert(self, title: str, isbn: int) -> None:
        """Adds a title and links it to an ISBN in O(L) time."""
        if not title or not title.strip():
            return
        normalized = title.strip().lower()
        node = self._root
        for char in normalized:
            if char not in node.children:
                node.children[char] = _TrieNode()
            node = node.children[char]
        if isbn not in node.isbn_refs:
            node.isbn_refs.add(isbn)
            self._word_count += 1

    def search_prefix(self, prefix: str, limit: int = 20) -> List[int]:
        """Finds up to `limit` ISBNs whose titles start with `prefix`."""
        if not prefix or not prefix.strip() or limit <= 0:
            return []
        normalized = prefix.strip().lower()
        node = self._root
        for char in normalized:
            if char not in node.children:
                return []
            node = node.children[char]

        results: List[int] = []
        self._collect_isbns(node, results, limit)
        return results

    def _collect_isbns(self, node: _TrieNode, results: List[int], limit: int) -> None:
        """Uses an explicit stack instead of recursion to avoid RecursionError on long titles."""
        stack: List[_TrieNode] = [node]
        while stack and len(results) < limit:
            current = stack.pop()
            for isbn in current.isbn_refs:
                results.append(isbn)
                if len(results) >= limit:
                    return
            for char in sorted(current.children.keys(), reverse=True):
                stack.append(current.children[char])

    def remove(self, title: str, isbn: int) -> bool:
        """Removes an ISBN reference from a title's end node."""
        if not title or not title.strip():
            return False
        normalized = title.strip().lower()
        node = self._root
        for char in normalized:
            if char not in node.children:
                return False
            node = node.children[char]
        if isbn in node.isbn_refs:
            node.isbn_refs.remove(isbn)
            self._word_count -= 1
            return True
        return False
