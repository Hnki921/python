# unweighted Graphs mimicing maps in real life
import array as arr



#class for creating objects that will store information only..
class Node:
    def__init__(self , cityId:'int' , cityName:'str' , cityArea:'float' ):
        self.cityId = cityId
        self.cityName = cityName
        self.cityArea = cityArea
        self.neighbours = array.array( 'i' , [])
        self.neighbourCount = 0
    
#class that will perform functions on nodes like connecting or disconntecting etc
class UnWeighedGraphs:
    def__init__(self):
        self.nodes = array.array('')