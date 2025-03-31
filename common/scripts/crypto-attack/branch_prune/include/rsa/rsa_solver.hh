#include "rsa/rsa_tools.hh"
#include <iostream>
#include <sstream> 
#include <assert.h>
#include <cmath>
#include "verbose.hh"
    enum BIT_E {
        ONE='1',
        ZERO='0',
        UKN='X',
    };
template<typename bignum_t=mpz_class>

class RSA_solver_helper{
    protected:
    using bignum_ptr=std::shared_ptr<bignum_t>;
    using bit_vector_t=std::vector<char>;

    size_t rsa_nbits=0;
    //shared between multiple workload
    bignum_ptr _E;
    bignum_ptr _N;
    bignum_t &E;
    bignum_t &N;
    //D branch
    bignum_t k;
    size_t tk;
    //DP,DQ
    bignum_t kp;
    bignum_t kq;
    size_t tkp;
    size_t tkq;

    //found
    public:
    bignum_t Q;
    bignum_t P;
    
    RSA_solver_helper(bignum_ptr E, bignum_ptr N, bignum_t k,size_t rsa_len):
        rsa_nbits(rsa_len),_E(E),_N(N),E(*_E),N(*_N),k(k){
            tk=tau_(k);
            tkp=0;
            tkq=0;
    }
    RSA_solver_helper(bignum_ptr E, bignum_ptr N, bignum_t k,bignum_t kp,bignum_t kq,size_t rsa_len):
        rsa_nbits(rsa_len),_E(E),_N(N),E(*_E),N(*_N),k(k),kp(kp),kq(kq){
            tk=tau_(k);
            tkp=tau_(kp);
            tkq=tau_(kq);
    }
    ~RSA_solver_helper(){
        //std::cout<<"RSA solver helper closing"<<std::endl;
    }
    protected:
    size_t rsa_len(){
        return rsa_nbits;
    }
    bignum_t d_from_bits(const bit_vector_t& v,size_t start_i,size_t nbit){
        bignum_t d=0;
        //exit if d is not correctly defined
        for(size_t i=start_i;(i<nbit&&i<v.size()) ;i++){
            char bit=v[i];
            if(bit==UKN)
                throw  std::runtime_error("can't build d if bits are UKN");
            d|=(((bit==ONE)?bignum_t(1):bignum_t(0))<<i);
        }
        return d;
    }
    std::string d_bits_str(const bit_vector_t& v)const{
        std::stringstream sout;
        for(char bit:v){
            switch (bit)
            {
            case ONE:
                sout<<'1';
                break;
            case ZERO:
                sout<<'0';
                break;
            default:
            case UKN:
                sout<<'X';
                break;
            }
        }
        return sout.str();
    }
    static void _correct_bits(bit_vector_t& v,size_t n=0){
        size_t i=0;
        for(i=0;i<v.size();i++){
            switch (v[i])
            {
            case 1:
            case '1':
                v[i]=ONE;
                break;
            case 0:
            case '0':
                v[i]=ZERO;
                break;
            default:
                v[i]=UKN;
                break;
            }
            if(n!=0 && n<=i && v[i]!=ZERO){
                std::cerr<<"too many bit provided "<<i<<">"<<n<<":"<<v[i]<<std::endl;
                throw std::runtime_error("Too many bit provided");
            }
        }
        
        //adding suplementary bit
        for(;i<n;i++){
            v.push_back(UKN);
        }
    }
    void correct_bits(bit_vector_t& v,size_t n=0){
        RSA_solver_helper<bignum_t>::_correct_bits(v,n);
    }
    size_t find_last_ukn_bit(bit_vector_t& v){
        size_t last_ukn_bit=0;
        for(size_t i=0;i<v.size();i++){
            if(v[i]==UKN){
                last_ukn_bit=i;
            }
        }
        return last_ukn_bit;
    }
    void correct_msb(bit_vector_t& dbits){
        bignum_t dtilde=d_tilde(k,N,E);
        for(size_t i=rsa_len()/2+2;i<rsa_len();i++){
            if(i>=dbits.size())
                exit(5);
            if(dbits[i]==UKN)
               dbits[i]=bit_(dtilde,i)?ONE:ZERO;
        }
    }
    void correct_lsb(bit_vector_t& dbits,size_t _tk){
        size_t _exp=_tk+1;
        bignum_t mod=(bignum_t(1))<<(_exp);
        bignum_t exp=-1;
        bignum_t dtilde=pow_(E,exp,mod);
        for(size_t i=0;i<_exp;i++){
            if(dbits[i]==UKN)
                dbits[i]=bit_(dtilde,i)?ONE:ZERO;
        }
    }


    bignum_ptr extend(bignum_t &x,size_t i,char bit){
        bignum_t out=x|(bignum_t(bit)<<i);
        return std::make_shared<bignum_t>(out);
    }
    bignum_ptr extendsetb(bignum_t &x,size_t i){
        bignum_ptr out=std::make_shared<bignum_t>(x);
        extendsetb_(*out,i);//extend and set bit
        return out;
    }

    char pq_cond(bignum_t& p,bignum_t& q,size_t i)const{
        bignum_t out=N-(p*q);
        return bit_(out,i);
    }
    //p,q,d define up to slice i (bit i is 0)
    char pqd_cond(bignum_t& p,bignum_t& q, bignum_t& d,size_t i)const{
        bignum_t out=k*(N+1)+1-k*(p+q)-E*(d);
        return bit_(out,i+tk);
    }

    //p,q,d define up to slice i (bit i is 0)
    char pdp_cond(bignum_t& p,bignum_t& dp,size_t i)const{
        //bignum_t mask=((bignum_t(1)<<(i))-1);
        bignum_t out=kp*(p-1)+1-E*(dp);
        return bit_(out,i+tkp);
    }

    //p,q,d define up to slice i (bit i is 0)
    char qdq_cond(bignum_t& q, bignum_t& dq,size_t i)const{
        //bignum_t mask=((bignum_t(1)<<(i))-1);
        bignum_t out=kq*(q-1)+1-E*(dq);
        return bit_(out,i+tkq);
    }
    //zili-kou cond
    //define up to slice i (bit i is 0)
    //(e*dp-1+kp)*(e*dq-1+kq)=N*kp*kq
    bignum_t zk_cond_temp=0;
    bool zk_cond(bignum_t& dp,bignum_t& dq,size_t i){
        if(zk_cond_temp==0)zk_cond_temp=kp*kq*N;

        bignum_t temp=(E*dp-1+kp)*(E*dq-1+kq);
        
        return mask_(temp,i)==mask_(zk_cond_temp,i);
    }
    bool zk_cond_extension(bignum_t& _dp,bignum_t& _dq,char dpbit,char dqbit,size_t i){
        bignum_t dp,dq;
        //assert(dpbit==0x1 || dpbit==0x0);
        //assert(dqbit==0x1 || dqbit==0x0);
        dp=extendb_(_dp,i+tkp,dpbit);
        dq=extendb_(_dq,i+tkq,dqbit);
        return zk_cond(dp,dq,i+1+std::min(tkp,tkq));
    }
    //bool for_cond(bignum_t & d,bignum_t& dp,bignum_t& dq,size_t i){
    //    bignum_t A=k*(d-dp)*(d-dq);//defined up to i
    //    bignum_t phi=(E*d);//defined up to i
    //    return 
    //}

    bool factor_check(bignum_t& p,bignum_t& q){
        if((p==1) || (q==1))
            return false;
        if((p)*(q)==N){
            P=p;Q=q;
            return true;
        }
        return false;
        
    }
    bool factor_overgrow_check(bignum_t& p,bignum_t& q){
        //return 1 -> (p*q==N)
        //return 0 -> (p*q<N) 
        // return p*q>N
        if((p==1) || (q==1))
            return 0;
        bignum_t prod=p*q;
        if (prod>N){
            return -1;
        }
        if(prod==N){
            P=p;Q=q;
            return 1;
        }
        // p*q<N
        return 0;
        
    }

    #define EXTEND_MAC(x,_x,i,bit) \
    if(bit)x=extendsetb(*_x,i);\
    else x=_x;
    
    #define EXTEND_REP(x,i,bit) \
    if(bit)x=extendsetb(*x,i);\


    void extend_pqd(bignum_ptr& p,bignum_ptr& q, bignum_ptr& d,
        char pbit, char qbit, char dbit,size_t i){
        EXTEND_REP(p,i,pbit);
        EXTEND_REP(q,i,qbit);
        EXTEND_REP(d,i+tk,dbit);
    }
    void extend_pqdpdq(bignum_ptr& p,bignum_ptr& q, 
        bignum_ptr& dp,bignum_ptr& dq,
        char pbit, char qbit, 
        char dpbit,char dqbit,
        size_t i){
        EXTEND_REP(p,i,pbit);
        EXTEND_REP(q,i,qbit);
        EXTEND_REP(dp,i+tkp,dpbit);
        EXTEND_REP(dq,i+tkq,dqbit);
    }
    void extend_pqddpdq(bignum_ptr& p,bignum_ptr& q, 
        bignum_ptr& d, bignum_ptr& dp,bignum_ptr& dq,
        char pbit, char qbit, 
        char dbit,char dpbit,char dqbit,
        size_t i){
        EXTEND_REP(p,i,pbit);
        EXTEND_REP(q,i,qbit);
        EXTEND_REP(d,i+tk,dbit);
        EXTEND_REP(dp,i+tkp,dpbit);
        EXTEND_REP(dq,i+tkq,dqbit);
    }
    enum BIT_E to_bit_e(char bit){
        return bit?ONE:ZERO;
    }


    bool cond_bit_match_e(enum BIT_E bit_e, enum BIT_E matching){
        return bit_e==UKN || (matching==bit_e);
    }
    bool cond_bit_differ_e(enum BIT_E bit_e, enum BIT_E differing){
        return bit_e==UKN || (differing!=bit_e);
    }
    bool cond_bit_match(enum BIT_E bit_e,char matching){
        return cond_bit_match_e(bit_e,to_bit_e(matching));
    }
    bool cond_bit_differ(enum BIT_E bit_e,char differing){
        return cond_bit_differ_e(bit_e,to_bit_e(differing));
    }

    bool compute_PQ_from_D(bignum_t d){
        //std::cout<<d<<std::endl;
        //return True if factorisation worked
        bignum_t L=d*E-1;
        bignum_t phi=L/k;
        //P is a root of
        //x^2 -(n+1-phi)x+n
        bignum_t b=(N+1-phi);
        bignum_t det=b*b-4*N;
        if(det<0)return false;
        det=sqrt_(det);
        bignum_t q0=(b-det)/2;
        if(q0>0){
            bignum_t p0=(b+det)/2;
            if(factor_check(p0,q0))
                return true;
        }
        return false;
    }
    bool compute_PQ_from_DP_DQ(bignum_t dp,bignum_t dq){
        //std::cout<<d<<std::endl;
        //edp=kp(p-1)+1
        //edq=kq(q-1)+1
        if(kp==0 || kq==0){
            return false;
        }
        bignum_t p=((E*dp-1)/kp)+1;
        bignum_t q=((E*dq-1)/kq)+1;
        return factor_check(p,q);
    }
    public:
    static void compute_kp_kq(bignum_t E,bignum_t N,bignum_t k,bignum_t &kp,bignum_t& kq){
        //kp is solution of
        // kp²-(k(N-1)+1)kp-k
        //kq=(kp^(-1)[e])/k [e]
        bignum_t b=((k*(N-1))+1);
        bignum_t delta_2=((b*b)+4*(k)); //c=-k
        bignum_t minus_1=-1;
        bignum_t det=sqrtmod_(delta_2,E);
        if(det==0){
            kp=0;
            kq=0;
            return;
        }
        if((delta_2-det*det)%E!=0){
            std::cerr<< det<<" is not a perfect square:"<<(delta_2-det*det)%E<<std::endl;
            throw std::runtime_error("incorrect determinant");
        }
        bignum_t w2=2;
        kp=(((b+det))/2)%E;
        bignum_t eq_p=(kp*kp-(k*(N-1)+1)*kp-k)%E;
        if(eq_p!=0){
            //trying the other solution
            kp=(((b+E-det))/2)%E;
            eq_p=(kp*kp-(k*(N-1)+1)*kp-k)%E;
        }

        kq=(-pow_(kp,minus_1,E)*k)%E;
        kq=(kq<0)?kq+E:kq;

        bignum_t eq_q=(kq*kq-(k*(N-1)+1)*kq-k)%E;

        if(eq_p!=0){
            std::cerr<<"for k:"<<k<<" bad kp:"<<kp<<"->"<<eq_p<<std::endl;
            kq=0;
            throw std::runtime_error("bad_kp");
        }
        if(eq_q!=0){
            std::cerr<<"for k:"<<k<<" bad kq:"<<kq<<"->"<<eq_q<<std::endl;
            kq=0;
            throw std::runtime_error("bad_kq");
        }

        //kp=(kp<0)?kp+E:kp;
        //kq=(kp<0)?kq+E:kq;
    }
    //From Zili Kou article
    static bool kp_kq_check(bignum_t& E,bignum_t N,bignum_t& kp,bignum_t& kq){
        if(kp==0 || kq==0){
            return false;
        }
        return ((kp-1)*(kq-1)-kp*kq*N)%E==0;
    }

    //static std::vector<bignum_t> find_k(bignum_t e, bignum_t N,std::vector<char> dbits);
    static std::vector<bignum_t> find_k(bignum_t e, bignum_t N,std::vector<char> dbits){
        size_t rsa_len=dbits.size();

        if(std::find(dbits.begin(),dbits.end(),'1') == dbits.end()&&
        std::find(dbits.begin(),dbits.end(),'0') == dbits.end()){
            //no information about k
            std::vector<bignum_t> out;
            for(bignum_t k=1;k<e;k++){
                out.push_back(k);
            }
            return out;
        }

        std::vector<std::pair<bignum_t,size_t>> kd;
        for(bignum_t k=1;k<e;k++){
            size_t bm=bit_match(d_tilde(k,N,e),dbits,rsa_len/2 +2,rsa_len);
            //std::cout<<"find_k("<<k<<")="<<bm<<std::endl;
            kd.push_back(std::pair<bignum_t,size_t>(
                k,bm));
        }
        
        std::sort(
            kd.begin(),kd.end(),
            [](std::pair<bignum_t,size_t> kd_p0,std::pair<bignum_t,size_t> kd_p1
            ){return kd_p0.second<kd_p1.second;}
        );
        std::vector<bignum_t> out;
        for(auto it:kd){
            out.push_back(it.first);
        }
        return out;
    }
    //producing an extensive list of all receivable d 
    static std::vector<bignum_t> sw_guess_bits(bit_vector_t d_approx,size_t p_size,size_t mask_b){
        std::vector<bignum_t> out={bignum_t(0)};
        size_t d_size=(p_size+mask_b);
        for(size_t i=0;i<d_size;i++){
            if(d_approx.size()<=i){
                throw std::runtime_error("sw_guess out of bound");
            }
            //upper 2b-2 bit
            if(i>=(d_size-(2*mask_b-2))){
                std::vector<bignum_t> old_out=out;
                if(d_approx[i]==UKN){
                    //bit=1
                    for(bignum_t& d: out){
                        d|=(bignum_t(1)<<i);
                    }
                    //bit=0
                    for(bignum_t& d: old_out){
                        out.push_back(d);
                    }
                    CVERBOSE<<"["<<i<<"]doubling d candidates ->"<<out.size()<<std::endl;
                }else if(d_approx[i]==ONE){
                    for(bignum_t& d: out){
                        d|=(bignum_t(1)<<i);
                    }
                }
            }else{
                if(d_approx[i]==ONE){
                    for(bignum_t& d: out){
                        d|=(bignum_t(1)<<i);
                    }
                }
            }
        }
        return out;
    }

    //Schindler–Wiemers modulo factor approximation

    //return x,y (with x/y ~ num/denom)
    static std::pair<bignum_t,bignum_t> sw_continued_fraction(bignum_t num,bignum_t denom,size_t mask_b){
        
        if(denom==0){
            throw std::runtime_error("zero denom in continued fraction");
        }
        //std::vector<bignum_t> cont_frac={};
        bignum_t rem=0;bignum_t tmp=0;
        bignum_t rem_bound=(bignum_t(1)<<(mask_b));
        bignum_t d=denom;bignum_t n=num;

        //restoring fraction
        bignum_t x=1,y=0;
        bignum_t n_x=0;
        bignum_t d_y=1;
        bignum_t tmp_x,tmp_y;

        do{
            tmp=n/d;
            rem=n%d;
            //cont_frac.push(tmp);
            n=d;
            d=rem;

            //computing the final fraction
            tmp_x=x;
            tmp_y=y;
            x=x*tmp+n_x;
            y=y*tmp+d_y;
            n_x=tmp_x;
            d_y=tmp_y;
        }while(rem>=rem_bound);
        //std::cout<<"continued frac:"<<num<<"/"<<denom<<"->"<<x<<"/"<<y<<std::endl;
        return std::pair<bignum_t,bignum_t>(x,y);
    }

    static double sw_comp_f_prob(bignum_t nom,bignum_t denom){
        double a=dfrac_(nom,denom);
        if(a==0)return -INFINITY;
        if(a<1.0d){
            return 11/12-((31*a)/60);
        }else if(a<2){
            return (-1/12)+(a/60)+(2/(3*a*a))-(1/(5*a*a*a*a));
        }else{//a>=2
            return (4/(3*(a*a*a)))-(1/(a*a*a*a));
        }
    }
    using candidate_entry_t=std::pair<bignum_t,bignum_t>;
    static candidate_entry_t sw_arg_max_valS(std::vector<candidate_entry_t>& candidates,size_t p_size,size_t mask_b){
        std::sort(candidates.begin(),candidates.end(),[](candidate_entry_t p,candidate_entry_t q){return p.first>q.first;});
        candidate_entry_t& out_cand=candidates[0];
        std::vector<int> w_vec={-4,-3-2,-1,1,2,3,4};
        bignum_t denom=((bignum_t(1)<<(p_size-2*mask_b)));
        double max_valS=-INFINITY;
        for(long i=0;((size_t)i)<candidates.size();i++){
            double total_valS=-INFINITY;
            for(auto w:w_vec){
                if((i+w)<0 || ((size_t)(i+w))>=candidates.size())
                    continue;//skipping this iteration
                if(total_valS==-INFINITY){
                    total_valS=0;
                }
                bignum_t& p1=candidates[i].first;
                bignum_t& p2=candidates[i+w].first;
                total_valS+=sw_comp_f_prob(
                    abs(p1-p2),
                    denom
                );
            }
            if(total_valS>max_valS){
                max_valS=total_valS;
                out_cand=candidates[i];
            } 
        }
        return out_cand;
    }
    static void sw_expore_possible_ps(std::vector<char>& d_i,std::vector<char>& d_j,std::vector<char>& d_k,
    std::vector<candidate_entry_t>& candidates,
    size_t p_size,size_t mask_b){
        bignum_t temp_p,x,y;
        bignum_t p_lower=(bignum_t(1)<<(p_size-1));
        bignum_t p_crit_lower=(bignum_t(1)<<(p_size/2-1));
        bignum_t p_greater=(bignum_t(1)<<(p_size));
        std::vector<bignum_t> D_i=sw_guess_bits(d_i,p_size,mask_b);
        std::vector<bignum_t> D_j=sw_guess_bits(d_j,p_size,mask_b);
        std::vector<bignum_t> D_k=sw_guess_bits(d_k,p_size,mask_b);
        CVERBOSE<<"->generated ("<<
            D_i.size()<<","<<D_j.size()<<","<<D_k.size()<<") candidates for D"<<std::endl;
        CVERBOSE<< "candidates for p:"<<candidates.size()<<std::endl; 
        size_t a=0;
        int critical=0;
        for(bignum_t& d_a:D_i){
            CVERBOSE<<"processing for each d_a ("<<a<<"/"<<D_i.size()<<") last:"<<critical<<"\n";
            critical=0;
            a++;
            for(bignum_t& d_b:D_j){
                for(bignum_t& d_c:D_k){
                    bignum_t d_a_c=abs(d_a-d_c);
                    bignum_t d_a_b=abs(d_a-d_b);
                    if(d_a_c==0 || d_a_b ==0) continue;
                    auto xy=RSA_solver_helper<bignum_t>::sw_continued_fraction(d_a_c,d_a_b,mask_b);
                    x=xy.first;y=xy.second;
                    if(y>=x){
                        temp_p=d_a_c/x;
                    }else{
                        temp_p=d_a_b/y;
                    }
                    if(temp_p>p_lower && temp_p<p_greater){
                        CVERBOSE<<"p~"<<temp_p<<std::endl;
                        CVERBOSE<<"r~"<<d_a/temp_p<<std::endl;
                        candidates.push_back(candidate_entry_t(temp_p,d_a));
                    }else{
                        //std::cerr<<"p'"<<temp_p<<":"<<dfrac_(temp_p,p_greater)<<std::endl;
                    }
                    if(temp_p<p_crit_lower){
                        critical++;
                    //    std::cerr<<"p'"<<temp_p<<":"<<dfrac_(temp_p,p_greater)<<std::endl;
                    //    goto end_guesses;
                    }
                    [[maybe_unused]] end_guess:;
                   
                }
            }
        }
    }

    //return a p/q approximation with upper 2b-2 bits of p defined
    static std::vector<char> sw_p_approx(std::vector<bit_vector_t> d_approx,size_t rsa_size,size_t mask_b){
        size_t p_size=rsa_size/2;
        for(size_t i=0;i<d_approx.size();i++){
            _correct_bits(d_approx[i],p_size+mask_b);
        }

        std::vector<candidate_entry_t> candidates;
        
        for(size_t i=0;i<d_approx.size();i++){
            for(size_t j=i+1;j<d_approx.size();j++){
                for(size_t k=j+1;k<d_approx.size();k++){
                    std::vector<char>& d_i=d_approx[i];
                    std::vector<char>& d_j=d_approx[j];
                    std::vector<char>& d_k=d_approx[k];
                    CVERBOSE<< "("<<i<<","<<j<<","<<k<<") guessing bits"<<std::endl;
                    sw_expore_possible_ps(d_i,d_j,d_k,candidates,p_size,mask_b);
                     if(candidates.size()>1000)
                        goto sort_candidates;
                }
            }
        }
        sort_candidates:
        if(candidates.size()==0){
            return std::vector<char>(p_size,'x');
        }
        //finding the best among candidates
        candidate_entry_t best_p_dp=sw_arg_max_valS(candidates,p_size,mask_b);
        bignum_t best_p=best_p_dp.first;
        bignum_t best_dp=best_p_dp.second;
        CVERBOSE<<"best_p:"<<best_p<<std::endl;
        CVERBOSE<<"best_pbit:"<<bignum_bin_str(best_p)<<std::endl;
        CVERBOSE<<"best_dp:"<<best_dp<<std::endl;
        CVERBOSE<<"best_dpbit:"<<bignum_bin_str(best_dp)<<std::endl;
        CVERBOSE<<"mask:"<<best_dp/best_p<<std::endl;
        bit_vector_t out_pbits=bit_vector_t(p_size,'X');
        for(size_t i=p_size-(2*mask_b-2);i<p_size;i++){
            out_pbits[i]=bit_(best_p,i)?ONE:ZERO;
        }
        return out_pbits;
    }

    //bool _recursive_carmichael_factor(bignum_t n,bignum_t L){
    //    //probabilistic function
    //    //return True if factorisation worked
    //    //bignum_t a=random_bignum(2,n-2);
    //    //bignum_t g=gcd_(a,n);
    //    return false;
    //}
};