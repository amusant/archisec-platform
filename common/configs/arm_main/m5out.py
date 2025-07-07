import m5
import os
import shutil

import m5.options
FILES_TO_BACKUP=[
    "gdb.ini",
    "label.csv",
]

FILES_NEEDED= FILES_TO_BACKUP+["report.txt"]

def backup_m5out_file(file,m5out,m5out_ll):
    file_path=f"{m5out}/{file}"
    file_path_ll=f"{m5out_ll}/{file}"
    print(f"M5OUT: updating file backup:{file_path} -> {file_path_ll}")
    if os.path.exists(file_path):
        print(f"M5OUT: {file_path} exists")
        if os.path.islink(file_path):
            #checking link
            if os.path.realpath(file_path)==os.path.realpath(file_path_ll):
                #link is ok -> finish
                return
            #link is broken
            if os.path.exists(file_path_ll):
                #repairing link using existing m5out_ll
                if os.path.getmtime(file_path)<os.path.getmtime(file_path_ll):
                    #if m5out file is more recent than m5out_ll file
                    #replacing the ll version with the m5out version
                    os.remove(file_path_ll)
                    shutil.copy(file_path,file_path_ll)
                os.remove(file_path)
                os.symlink(os.path.relpath(file_path_ll,m5out),file_path)
                return
            else:
                #linked file does not exist so we have to create a backup
                #we put a copy in the m5out dir and continue
                real_path=os.path.realpath(file_path)
                os.remove(file_path)
                shutil.copy(real_path,file_path)
                pass
        #file is not a link so it must be backup in m5out_ll
        #and replace by a link
        shutil.copy(file_path,file_path_ll)
        os.remove(file_path)
        os.symlink(os.path.relpath(file_path_ll,m5out),file_path)
        return
    #file is not present in the m5out_dir
    #we have to create a symlink from the m5out_ll dir
    if not os.path.exists(file_path_ll):
        raise Exception(f"Missing file {file_path_ll}")
    #file exist in the m5out_ll dir
    #maybe m5out_file is a broken link
    if os.path.islink(file_path):
        os.remove(file_path)
    os.symlink(os.path.relpath(file_path_ll,m5out),file_path)
    #symlink created
    return
                
    
def backup_m5out(args,m5out=m5.options.outdir,update_m5out=True):
    if "m5out_ll" in m5out:
        m5out=m5out.replace("m5out_ll","m5out",1)
        if not os.path.exists(m5out):
            os.makedirs(m5out)
        if update_m5out:
            m5.core.setOutputDir(m5out)
            m5.options.outdir=m5out
    m5out_ll=m5out.replace("m5out","m5out_ll",1)
    #ensuring both folder exist
    os.makedirs(m5out_ll,exist_ok=True)
    for file in FILES_TO_BACKUP:
        backup_m5out_file(file,m5out,m5out_ll)
        
    for file in os.listdir(m5out_ll):#creating symlink of everything in m5out_ll
        if file not in FILES_TO_BACKUP: #we already backup thouse
            backup_m5out_file(file,m5out,m5out_ll)
    #Special case for readfile
    #m5out/readfile exist -> use this and backup it in m5out_ll if it is not
    #m5out_ll/readfile exist -> use this version as a backup
    #m5out/readfile does not exist -> create a tmpfile (no backup)
    #tmpfile has been modified (timestamp>original_timestamp), transform into a real readfile
    readfile=args.readfile
    if readfile!="":
        tmpfile=f"{m5out}/{readfile}.tmp"
        tmpfile_ll=f"{m5out_ll}/{readfile}.tmp"
        if os.path.exists(tmpfile):
            if os.path.getmtime(tmpfile)<os.path.getmtime(args.readfile):
                #tmpfile is more recent than its original source
                print(f"{tmpfile} has been modified, it will be renamed and backup")
                shutil.move(tmpfile,f"{m5out}/{readfile}")
        if os.path.exists(f"{m5out}/{readfile}") or os.path.exists(f"{m5out_ll}/{readfile}"):
            backup_m5out_file(readfile,m5out,m5out_ll)
            return
        if not os.path.exists(tmpfile):
            if os.path.exists(tmpfile_ll):
                os.remove(tmpfile_ll)
            shutil.copy(readfile,tmpfile_ll)
            if os.path.islink(tmpfile):
                os.remove(tmpfile)
            os.symlink(os.path.relpath(tmpfile_ll,m5out),tmpfile)

def create_subrun(args):
    #create a new subrun directory
    #We don"t change m5out to this subrun
    i=0
    new_name=m5.options.outdir+"/"+f"subrun-{i}"
    while os.path.exists(new_name):
        i+=1
        new_name=m5.options.outdir+"/"+f"subrun-{i}"
    os.mkdir(new_name)
    #    FILES_NEEDED
    for f in FILES_NEEDED:
        os.symlink("../"+f,new_name+"/"+f)


    #m5.core.setOutputDir(new_name)
    #m5.options.outdir=new_name
    
def init_m5out(args):
    
    backup_m5out(args)
    #backup_m5out updates "m5.options.outdir" if neeeded

    m5out=m5.options.outdir
    #updating arg.readfile
    if os.path.exists(f"{m5out}/{args.readfile}"):
        args.readfile=f"{m5out}/{args.readfile}"
    elif os.path.exists(f"{m5out}/{args.readfile}.tmp"):
        args.readfile=f"{m5out}/{args.readfile}.tmp"
    #prepare sub-runs
    #create_subrun(args)
    print("M5OUT:",m5.options.outdir)
    
def backup_all_m5out(args):
    all_m5out_dir= [root for root, subdirs, files in os.walk("m5out") if len(set(FILES_TO_BACKUP).intersection(files))>0 and root!="m5out/root" ]
    for m5out in all_m5out_dir:
        backup_m5out(args,m5out,False)  
        
def create_m5out(args):
    backup_m5out(args)
    #backup_m5out updates "m5.options.outdir" if neeeded
    print("CREATE_M5OUT:",m5.options.outdir)
    m5out=m5.options.outdir
    #updating arg.readfile
    if os.path.exists(f"{m5out}/{args.readfile}"):
        args.readfile=f"{m5out}/{args.readfile}"
    elif os.path.exists(f"{m5out}/{args.readfile}.tmp"):
        args.readfile=f"{m5out}/{args.readfile}.tmp"