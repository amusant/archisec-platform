
import subprocess
import os
def reconstruct_private_pem(dp_sm,dq_sm,window_bitsize,pub_file,out_file,thread_count=20):
    
    main=os.path.dirname(__file__)+"/main"
    #print(main,dp_sm)
    cmd_args=[main,"SM-crt",
              "--pub",f"{pub_file}",
              "--dp-SM", f"{dp_sm}", 
              "--dq-SM", f"{dq_sm}",
              "--thread",f"{thread_count}" ,
              "--window", f"{window_bitsize}",
              "--priv-out", f"{out_file}"
    ]
    #f=open("test.out","w+")
    out=subprocess.run(cmd_args,capture_output=True)
    #print(out.stdout)
    #print(out.stderr)
    #print(out.args)
    #f.close()