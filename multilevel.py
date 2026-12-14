class grandparent():
    def feature_grandparent(self):
        print("grand parent features...")

class parent(grandparent):
    def feature_parent(self):
        print("parent features...")

class child(parent):
    def feature_child(self):
        print("child feature...")


c=child()
c.feature_grandparent()
c.feature_parent()
c.feature_child()