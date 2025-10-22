import sys 

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1 


def getHeight(node):
    if not node:
        return 0
    return node.height

def getBalance(node):
    if not node:
        return 0
    return getHeight(node.left) - getHeight(node.right)

def updateHeight(node):
    if node:
        node.height = 1 + max(getHeight(node.left), getHeight(node.right))

def rotate_right(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    updateHeight(y)
    updateHeight(x)

    return x

def rotate_left(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    updateHeight(x)
    updateHeight(y)

    return y

class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if not node:
            return Node(value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            return node 
        
        updateHeight(node)
        
        balance = getBalance(node)

        if balance > 1 and getBalance(node.left) >= 0:
            return rotate_right(node) #faltaba el return en todos los casos
        elif balance > 1 and getBalance(node.left) < 0:
            node.left = rotate_left(node.left)
            return rotate_right(node) 
        elif balance < -1 and getBalance(node.right) <= 0:
            return rotate_left(node)
        elif balance < -1 and getBalance(node.right) > 0:
            node.right = rotate_right(node.right)
            return rotate_left(node) 
        
        return node 
    
    #FUNCION IN-ORDEN
    def inorden(self, nodo):
        if nodo is None:
            return
        self.inorden(nodo.left)
        print(nodo.value)
        self.inorden(nodo.right)
    
    #FUNCION DE ELIMINACION
    def MinimumValueNode(self, nodo):
        current = nodo
        while current.left:
            current = current.left
        return current
    
    def delete(self, val, nodo):
        if nodo is None:
            return nodo

        if val < nodo.value:
            nodo.left = self.delete(val, nodo.left)
        elif val > nodo.value:
            nodo.right = self.delete(val, nodo.right)
        else:
            #Caso 1 y 2: nodo con uno o ningún hijo
            if nodo.left is None:
                temp = nodo.right
                nodo = None
                return temp
            elif nodo.right is None:
                temp = nodo.left
                nodo = None
                return temp

            #Caso 3: nodo con dos hijos
            temp = self.MinimumValueNode(nodo.right)
            nodo.value = temp.value
            nodo.right = self.delete(temp.value, nodo.right)

        if nodo is None:
            return nodo


        updateHeight(nodo)

        balance = getBalance(nodo)

        if balance > 1 and getBalance(nodo.left) >= 0:
            return rotate_right(nodo)
        if balance > 1 and getBalance(nodo.left) < 0:
            nodo.left = rotate_left(nodo.left)
            return rotate_right(nodo)
        if balance < -1 and getBalance(nodo.right) <= 0:
            return rotate_left(nodo)
        if balance < -1 and getBalance(nodo.right) > 0:
            nodo.right = rotate_right(nodo.right)
            return rotate_left(nodo)

        return nodo

avl = AVLTree()
values_to_insert = [10, 20, 30, 40, 50, 25]

print("Insertando valores:", values_to_insert)
for val in values_to_insert:
    avl.insert(val)

print("\n--- Después de inserciones ---")
print("Recorrido inorden del árbol:")
avl.inorden(avl.root)

print("---------------")
print("Inorden luego de eliminar 40")
avl.delete(40, avl.root)
avl.inorden(avl.root)

print("---------------")
print("Inorden luego de agregar 15")
avl.insert(15)
avl.inorden(avl.root)