# method resolution order(MRO)
# call by class.mro()


class Father:

    def skill():
        pass



class Mother:

    def skill():
        pass


class Child:
    pass


# strict MRO

# super() key is  refer parent class in multiple inheritance


#----------------------------- multiple inheritance

class A:

    pass

class B(A):
    pass

class C(A):
    pass


class D(B,C):

    pass



# ----------------------------------------muitilevel inhertance

class A:

    pass

class B(A):
    pass


class C(B):



    pass

# ---------------------------------------------------------------------------------Deligation,container

# i think conatainer class it is 
class main:

    class subCklass:

        class subClass2:

            pass


        