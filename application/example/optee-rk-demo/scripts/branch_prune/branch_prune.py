
import math
import random
import Crypto.Util.number
import itertools 
import threading
def bit_(A,i):
      return ((A>>i)&1)  
def slice_(A,i):
    return A&((1<<(i))-1)
def tau(x):
    i = 0
    while x % 2 == 0:
        x //= 2
        i += 1
    return i

        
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
    def print(self,*args):
        print(*args)
        pass
    def d_len(self):
        return len(self._d_bits)
    def bit_enum(self,b):
        if b in ["x","X"]:
            return (0,1)
        else:
            return (b,)
    def p_bits(self,i):
        if(i==0):
            return (1,)
        else:
            return (1,0)
    def q_bits(self,i):
        if(i==0):
            return (1,)
        else:
            return (1,0)
    def _correct_lsb(self,d_bits,exp):
        inv = pow(self._e, -1, 2 ** exp)
        for i in range(exp):
            d_bits[i] = (inv >> i) & 1 
    def _correct_msb(self,d_bits,d_tilde):        
        for i in range(self.d_len()//2+2,self.d_len()):
               d_bits[i]=bit_(d_tilde,i)
    
    def pq_c(self,p,q,i):
        N=self._N
        #if i==0:
        #    return True
        return bit_(N-p*q,i)
    def pqd_c(self,p,q,d,i):
        #if i==0:
        #    return True
        N,e=self._N,self._e
        k=self._k
        return bit_((k*(N+1)+1-k*(p+q)-e*d),i+self._tau_k)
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
    
    def branch_pqd(self,_p,_q,_d,i):
        c_pq=self.pq_c(_p,_q,i)
        c_pqd=self.pqd_c(_p,_q,_d,i)
        tau_k=self._tau_k
        pbits=self.p_bits(i)
        qbits=self.q_bits(i)
        dbits=self.bit_enum(self._d_bits[i+tau_k]) if i+tau_k<len(self._d_bits) else (0,)
        for pbit,qbit,dbit in itertools.product(pbits,qbits,dbits):
            c1=(c_pq==pbit^qbit)
            c2=(c_pqd==pbit^qbit^dbit)
            if i==0 or (c1 and c2):
                r=self.forward_pqd(_p,_q,_d,i,pbit,qbit,dbit)
                if r!=None:
                    return r
            else:
                self.print("pruning_pqd:",(_p,_q,_d),i,(pbit,qbit,dbit),(c1,c2))
        return None
    def forward_pqd(self,_p,_q,_d,i,p_bit,q_bit,d_bit):
        d=_d|(d_bit<<(i+self._tau_k))
        p=_p|(p_bit<<i)
        q=_q|(q_bit<<i)
        self.print("branch_pqd",(p,q,d),i+1)
        if i+1 >=self._max_i:
            if p*q==self._N:
                print("found",(p,q,d))
                return (p,q,d)
            else:
                self.print("leaf point=",(p,q,d))
                return None
        self.branch("branch_pqd",p,q,d,i+1)
        return None
    def _branch(self,fn_str,*args):
        f=getattr(self,fn_str)
        ret=f(*args)
        if ret!=None:
            print("result found=",ret)
            self._root.results.append(ret)
            exit(0)
           
    def branch(self,fn_str,*args,temp=None):
        thread = threading.Thread(target=self,args=(fn_str,*args))
        thread.start()
    def __call__(self,*args):
        return self._branch(*args)
        
    def start(self):
        kd=self.find_kd()
        for k,d_tilde in kd:
            _tau=tau(k)
            print("using k=",k,"tau=",_tau,"d=",d_tilde)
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
            temp.branch("branch_pqd",0,0,d,0)
            
                
                
if __name__=="__main__":
    n_bit=16
    p=47419
    q=25349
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
    while(True):
        pass
    print(solver.results)