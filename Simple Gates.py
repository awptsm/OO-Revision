class LogicGate:

    def __init__(self,n):
        self.name = n
        self.output = None

    def getLabel(self):
        return self.name

    def getOutput(self):
        self.output = self.performGateLogic()
        return self.output


class BinaryGate(LogicGate):

    def __init__(self,n):
        super(BinaryGate, self).__init__(n)

        self.pinA = None
        self.pinB = None

    def getPinA(self):
        if self.pinA == None:
            return int(input("Enter Pin A input for gate "+self.getLabel()+"-->"))
        else:
            return self.pinA.getFrom().getOutput()

    def getPinB(self):
        if self.pinB == None:
            return int(input("Enter Pin B input for gate "+self.getLabel()+"-->"))
        else:
            return self.pinB.getFrom().getOutput()

    def setNextPin(self,source):
        if self.pinA == None:
            self.pinA = source
        else:
            if self.pinB == None:
                self.pinB = source
            else:
                print("Cannot Connect: NO EMPTY PINS on this gate")


class AndGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)

    def performGateLogic(self):

        a = self.getPinA()
        b = self.getPinB()
        if a==1 and b==1:
            return 1
        else:
            return 0

class OrGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)

    def performGateLogic(self):

        a = self.getPinA()
        b = self.getPinB()
        if a ==1 or b==1:
            return 1
        else:
            return 0

class UnaryGate(LogicGate):

    def __init__(self,n):
        LogicGate.__init__(self,n)

        self.pin = None

    def getPin(self):
        if self.pin == None:
            return 0
        else:
            return self.pin.getFrom().getOutput()

    def setNextPin(self,source):
        if self.pin == None:
            self.pin = source
        else:
            print("Cannot Connect: NO EMPTY PINS on this gate")


class NotGate(UnaryGate):

    def __init__(self,n):
        UnaryGate.__init__(self,n)

    def performGateLogic(self):
        if self.getPin():
            return 0
        else:
            return 1


class Connector:

    def __init__(self, fgate, tgate):
        self.fromgate = fgate
        self.togate = tgate

        tgate.setNextPin(self)

    def getFrom(self):
        return self.fromgate

    def getTo(self):
        return self.togate

class NorGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)
        
    def performGateLogic(self):

        a = self.getPinA()
        b = self.getPinB()

        if a == 1 or b ==1:
            return 0
        else:
            return 1

class NandGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)
    
    def performGateLogic(self):

        a = self.getPinA()
        b = self.getPinB()

        if a == 1 and b == 1:
            return 0
        else:
            return 1

class XorGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)
    
    def performGateLogic(self):
        
        a = self.getPinA()
        b = self.getPinB()

        if a != b:
            return 1
        else:
            return 0

class XnorGate(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)

    def performGateLogic(self):

        a = self.getPinA()
        b = self.getPinB()

        if a == b:
            return 1
        else:
            return 0

class JK_FlipFlop(BinaryGate):

    def __init__(self,n):
        BinaryGate.__init__(self,n)
        self.q = 0
        self.next_q = 0
        self.evaluated = False

    def performGateLogic(self):
        if self.evaluated:
            return self.q
        
        self.evaluated = True
        self.q = self.next_q

        j = self.getPinA()
        k = self.getPinB()

        if j == 0 and k == 0:
            self.next_q = self.q
        
        elif j == 0 and k == 1:
            self.next_q = 0
        
        elif j == 1 and k == 0:
            self.next_q = 1

        else:  
            self.next_q = 1 - self.q  
        
        
        return self.q
    
class Switch(UnaryGate):

    def __init__(self,n):
        UnaryGate.__init__(self,n)
        self.state = 0

    def setState(self, value):
        self.state = value

    def performGateLogic(self):
        return self.state
    
        

class Power(UnaryGate):

    def __init__(self,n):
        UnaryGate.__init__(self,n)

    def performGateLogic(self):
        return 1

    



def main():
    
    
    s1 = Switch("S1")
    p1 = Power("P1")
    a1 = AndGate("A1")
    a2 = AndGate("A2")
    a3 = AndGate("A3")
    n1 = NotGate("N1")
    n2 = NotGate("N2")
    j1 = JK_FlipFlop("J1")
    j2 = JK_FlipFlop("J2")
    c1 = Connector(s1,a1)
    c2 = Connector(s1,n1)
    c3 = Connector(s1,a2)
    c4 = Connector(a1, j1)
    c5 = Connector(j2,a1)
    c6 = Connector(n1, j1)
    c7 = Connector(j1,n2)
    c8 = Connector(n2, a2)
    c9 = Connector(a2, j2)
    c10 = Connector(p1, j2)
    c11 = Connector(n2, a3)
    c12 = Connector(j2, a3)

    while True:
        button_press = int(input("Button Pressed? "))

        s1.setState(button_press)

        j1.evaluated = False
        j2.evaluated = False

        print(a3.getOutput())


main()

