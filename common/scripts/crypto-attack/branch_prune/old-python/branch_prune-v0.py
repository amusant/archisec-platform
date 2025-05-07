
import math
import random
import Crypto.Util.number

def bit_(A,i):
      return ((A>>i)&1)  
def slice_(A,i):
    return A&((1<<(i))-1)
def tau(x):
    i=1
    while(x%(1<<i)==0):
        i+=1
    return i-1
        
class BranchPruneRSA:
    def __init__(self,max_i,e,N,d_bits,k=None,root=None) -> None:
        self._max_i=max_i
        self._N=N
        self._e=e
        self._d_bits=d_bits
        if len(self._d_bits)<self._max_i*2:
            self._d_bits=(self._max_i-len(self._d_bits))*[0]+self._d_bits
        self._k=k
        if k!=None:
            self._tau_k=tau(k)
        #self._p=None
        #self._q=None
        self._i=0
        self._root=root
        if self._root==None:
            self._root=self
            self.results=[]
    def d_len(self):
        return len(self._d_bits)
    def bit_enum(self,b):
        if b in ["x","X"]:
            return (0,1)
        else:
            return (b,)

    def _correct_lsb(self,d_bits,exp):
        inv = pow(self._e, -1, 2 ** exp)
        for i in range(exp):
            d_bits[i] = (inv >> i) & 1 
    def _correct_msb(self,d_bits,d_tilde):        
        for i in range(self.d_len()//2+2,self.d_len()):
               d_bits[i]=bit_(d_tilde,i)
    def N(self,i):
        return slice_(self._N,i)
    def E(self,i):
        return slice_(self._e,i)
    def check_pq(self,p,q,p_bit,q_bit,i):
        N=self._N
        #if i==0:
        #    return True
        return bit_(N-p*q,i)==(p_bit^q_bit)
    def check_d(self,p,q,d,p_bit,q_bit,d_bit,i):
        #if i==0:
        #    return True
        N=self._N
        e,k=self._e,self._k
        d_i=slice_(d,i)
        c=bit_(k*(N+1)+1-k*(p+q)-e*d,i+self._tau_k)
        return c== (p_bit^q_bit^d_bit)
    def find_kd(self):
        def _bit_matching(d,d_bits):
            out=0
            for i in range(len(d_bits) // 2 + 2, len(d_bits)):
                out+=1 if d_bits[i]==bit_(d,i)else 0
            return out
        e=self._e
        d_bits=self._d_bits
        d_ks=[ (k,(k*(self._N+1)+1)//e) for k in range(1,e)]
        d_ks=sorted(d_ks,key=lambda k:_bit_matching(k[1],d_bits),reverse=True)
        return d_ks
    
    
    def forward_pq(self,_p,_q,_d,i,p_bit,q_bit):
        print("branch_pq:",(_p,_q),"->",(p_bit,q_bit),i)
        if not self.check_pq(_p,_q,p_bit,q_bit,i):
            print("pruning_pq:",(_p,_q,_d),(p_bit,q_bit),i)
            return None#Pruning
        dbits= self._d_bits[i+self._tau_k] if i+self._tau_k<len(self._d_bits) else 0
        for dbit in self.bit_enum(dbits):
            self.branch("forward_d",_p,_q,_d,i,p_bit,q_bit,dbit)
    def forward_d(self,_p,_q,_d,i,p_bit,q_bit,d_bit):
        print("branch_d:",_d,"->",d_bit,i)
        if not self.check_d(_p,_q,_d,p_bit,q_bit,d_bit,i):
            print("pruning_d:",(_p,_q,_d),(p_bit,q_bit,d_bit),i)
            return None#Pruning
        d=_d|(d_bit<<(i+self._tau_k))
        p=_p|(p_bit<<i)
        q=_q|(q_bit<<i)
        if i+1 >=self._max_i:
            if p*q==self._N:
                return (p,q,d)
            else:
                print("leaf point=",(p,q,d))
                return None
        for qbit,pbit in ((1,0),(0,1),(1,1),(0,0)):
            self.branch("forward_pq",p,q,d,i+1,pbit,qbit)

    def _branch(self,fn_str,*args):
        f=getattr(self,fn_str)
        ret=f(*args)
        if ret!=None:
            print("result found=",ret)
            exit(0)
            self._root.results.append(ret)
    def branch(self,fn_str,*args,temp=None):
        if temp==None:
            temp=BranchPruneRSA(self._max_i,self._e,self._N,self._d_bits,self._k,self._root)
        temp._branch(fn_str,*args)
        
    def start(self):
        kd=self.find_kd()
        for k,d_tilde in kd:
            _tau=tau(k)
            print("using k=",k,"tau=",_tau)
            #importing the half MSB bits
            d_bits=self._d_bits.copy()
            #self._correct_msb(d_bits,d_tilde)
            #self._correct_lsb(d_bits,_tau+2)   
            print("original dbits:","".join([str(a)for a in self._d_bits]))
            print("refined dbits: ","".join([str(a)for a in d_bits]))
            #launching the process
            temp=BranchPruneRSA(self._max_i,self._e,self._N,d_bits,k,self._root)
            d=0
            for i in range(_tau):
                d|=(d_bits[i]<<i)
            print("startup D=",d)
            for qbit,pbit in ((1,1),):
                temp.branch("forward_pq",0,0,d,0,pbit,qbit)
            
                
                
if __name__=="__main__":
    n_bit=32
    p=Crypto.Util.number.getPrime(n_bit)
    q=Crypto.Util.number.getPrime(n_bit)
    phi_n=(p-1)*(q-1)//math.gcd((p-1),(q-1))
    n=q*p
    e=37
    d=pow(e,-1,phi_n)
    
    d_bits=[bit_(d,i)
           for i in range(n_bit*2)]
    print("solution:",(p,q,d))
    print("solution d","".join([str(bit_(d,i)) for i in range(n_bit*2)]))
    print("exact k=",e*d//phi_n)
    print("problem:",(e,n))
    print("incomplete d",d_bits)
    solver= BranchPruneRSA(n_bit,e,n,d_bits)
    solver.start()
    print(solver.results)