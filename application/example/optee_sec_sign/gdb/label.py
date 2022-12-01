"""
This file contains the logic for parsing the label CSV
This the file that centralizes the key point in the algorithm
"""
import re
class Label:
    @staticmethod
    def match(l):
        g=l.split(";")
        try:
                return Label(g)
        except:
                print("error on ",l)
        return None
    def __init__(self,m:list):
        self.type=int(m[0])
        self.name=str(m[1])
        self.pos=str(m[2])
        self.length=int(m[3])
        self.info=m[4].split(',')
        
    def __str__(self):
        return self.name
    def __repr__(self):
        return f"{self.type};{self.name};{self.pos};{self.length};{self.info};"
    
def gen_label_list(csv_file):
    out=[]
    with open(csv_file,"r") as f:
        for l in f.readlines():
            lab=Label.match(l)
            if lab!=None:
                out.append(lab)
    return out
                
if __name__ == "__main__":
    li=label_list("gdb/label.csv")
    print(li)