# by Kami Bigdely
# REFACTORED:
# 1. Extracted a 'Shape' superclass to manage common state and behavior.
# 2. Moved the 'visible' attribute and its control methods
#    ('set_visible', 'hide', 'make_visible') into the 'Shape' superclass.
# 3. Used the 'Template Method' pattern: The superclass 'display()'
#    now handles the visibility check and calls an abstract 'draw()'
#    method, which subclasses must implement. This fixes a bug
#    where 'Circle' would draw even if invisible.
# 4. Defined 'get_center()' as an abstract method in the 'Shape'
#    interface, forcing subclasses to implement it.

from abc import ABC, abstractmethod

# 1. Extracted Superclass
class Shape(ABC):
    """
    An abstract base class for all shapes, handling
    common properties like visibility.
    """
    def __init__(self, visible=True):
        self.visible = visible
        
    def display(self):
        """
        Template Method: Handles the common logic (visibility check)
        before calling the subclass's specific drawing logic.
        """
        if self.visible:
            self.draw()
            
    def set_visible(self, is_visible):
        """Sets the shape's visibility."""
        self.visible = is_visible
        
    def hide(self):
        """A convenience method to hide the shape."""
        self.set_visible(False)
        
    def make_visible(self):
        """A convenience method to make the shape visible."""
        self.set_visible(True)
    
    @abstractmethod
    def draw(self):
        """The specific drawing logic, to be implemented by subclasses."""
        pass
        
    @abstractmethod
    def get_center(self):
        """Calculates the center, to be implemented by subclasses."""
        pass


class Circle(Shape):
    def __init__(self, x, y, r, visible=True):
        # Call the superclass's constructor
        super().__init__(visible)
        self.center_x = x
        self.center_y = y
        self.r = r
        
    def draw(self):
        """Implementation of the abstract draw method."""
        print('drew the circle.')
        
    def get_center(self):
        """Implementation of the abstract get_center method."""
        return self.center_x, self.center_y
    
    
class Rectangle(Shape):
    def __init__(self, x, y, width, height, visible=True):
        # Call the superclass's constructor
        super().__init__(visible)
        # left-bottom corner.
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        
    def draw(self):
        """Implementation of the abstract draw method."""
        print('drew the rectangle.') # Fixed typo "rectable"
            
    def get_center(self):
        """Implementation of the abstract get_center method."""
        return self.x + self.width/2, \
               self.y + self.height/2 


if __name__ == "__main__":
    circle = Circle(0, 0, 10, False)
    # These methods are now inherited from Shape:
    circle.set_visible(True) 
    circle.display()
    print('center point', circle.get_center())

    rect = Rectangle(10, 10, 20, 5)
    # These methods are also inherited:
    rect.hide()
    rect.display() # does not display because it's hidden (logic in Shape).
    rect.make_visible()
    rect.display()
    print('center point', rect.get_center())