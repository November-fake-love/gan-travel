"""多叉树实现楼中楼评论结构。"""


class CommentNode:
    def __init__(self, comment_id, author, content, ts=None,
                 rating=5, likes=0):
        self.id = comment_id
        self.author = author
        self.content = content
        self.ts = ts
        self.rating = rating
        self.likes = likes
        self.children = []

    def to_dict(self):
        return {
            'id': self.id,
            'author': self.author,
            'content': self.content,
            'rating': self.rating,
            'likes': self.likes,
            'created_at': self.ts.isoformat() if self.ts else '',
            'children': [c.to_dict() for c in self.children],
        }


class CommentTree:
    def __init__(self):
        self._nodes = {}
        self.roots = []

    def add_comment(self, comment_id, author, content,
                    parent_id=None, ts=None, rating=5, likes=0):
        node = CommentNode(comment_id, author, content, ts,
                           rating=rating, likes=likes)
        self._nodes[comment_id] = node
        if parent_id is None:
            self.roots.append(node)
        else:
            parent = self._nodes.get(parent_id)
            if parent is None:
                raise KeyError(f'parent comment {parent_id} not found')
            parent.children.append(node)
        return node

    def find(self, comment_id):
        return self._nodes.get(comment_id)

    def flatten(self):
        out = []

        def walk(node, depth):
            out.append((depth, node))
            for child in node.children:
                walk(child, depth + 1)

        for root in self.roots:
            walk(root, 0)
        return out
