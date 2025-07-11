#include <iostream>
#include <string>
#include <unistd.h>
#include <vector>
#include <array>
#include <stdio.h>
#include <string.h>
#include <string>
#include <algorithm>
#include "m5_tools.h"
#include <stdlib.h>
#include <map>


class BaseFileOutput{
    static std::map<std::string,BaseFileOutput*> created_files;
    static std::map<std::string,std::string> filename_convert;
    static std::string check_filename(std::string filename){
        //return a valid filename 
        //(avoid conflict when it enter the convert_file map for the first time)
        auto filename_convert_it=filename_convert.find(filename);

        if(filename_convert_it!=filename_convert.end()){
            //we already have a valid filename
            return filename_convert_it->second;
        }


        //we have not already created a file associated with this filename
        // no valid_filename was associated with it
        int i=0;std::string valid_filename=filename;
        while(access(valid_filename.c_str(), F_OK) == 0){
            //as long as the file designated by filename still exist
            valid_filename=std::string(filename)+"."+std::to_string(i);
            i++;
        }
        //valid_filename is now correct : *we just have to register its new name
        filename_convert[filename]=valid_filename;
        return valid_filename;
    }
    static BaseFileOutput& filename_to_object(const char* filename){
        std::string curr_file=check_filename(std::string(filename));
        BaseFileOutput* fo;

        auto created_file_it=created_files.find(curr_file);
        //HERE: the file name is correct : * doesn't exist or created by US

        if(created_file_it==created_files.end()){
            //we are now sure that the file designated by curr_file doesn't exist
            
            printf("creating new output file:%s\n",curr_file.c_str());
            created_files[curr_file]=new_file(curr_file.c_str());
            fo=created_files[curr_file];
        }else{
            //we already created this file
            fo=created_file_it->second;
        }
        return *fo;
    }
    static void delete_file_it(std::map<std::string,BaseFileOutput*>::iterator
        it){
            delete(it->second);
            created_files.erase(it);
    }
    private:
    static BaseFileOutput* new_file(const char* filename);
    protected:
    std::string filename;
    
    public:
    BaseFileOutput(const char* _filename):
    filename(_filename){};
    std::string to_human_size(size_t len){
        std::vector<std::string> suffixes={"","K","M","G","T","P"};
        size_t curr_len=len; 
        size_t i=0;
        while(curr_len>1000){
            curr_len/=1000;
            if((i+1)>=suffixes.size())
                break;
            i++;
        }
        return std::to_string(curr_len)+suffixes[i];
    }
    
    static BaseFileOutput& get_file(const char* filename);
    static void close_file(const char* filename){
        auto close_file_it=created_files.find(std::string(filename));
        if(close_file_it!=created_files.end()){
           delete_file_it(close_file_it);
        }
    };
    static void close_all_files(void){
        auto created_file_it=created_files.begin();
        while(created_file_it!=created_files.end()){
            delete_file_it(created_file_it);
            //we just invalidated all iterators
            created_file_it=created_files.begin();
        }
    }

    virtual size_t curr_offset()=0;
    virtual void push(char* buffer,size_t len)=0;
    void close(){
        close_file(filename.c_str());
    }
    virtual ~BaseFileOutput(){

    }
};