#include "file_out.hh"
#include <vector>

std::map<std::string,BaseFileOutput*> BaseFileOutput::created_files;
std::map<std::string,std::string> BaseFileOutput::filename_convert;

class M5FileOutput: public BaseFileOutput{
    size_t _curr_offset;
    public:
    M5FileOutput(const char* _filename):BaseFileOutput(_filename),
    _curr_offset(0){
    }
    size_t curr_offset()override{return _curr_offset;};
    void push(char* buffer,size_t len)override{
        size_t out=m5_write_file((void*)buffer,len,curr_offset(),filename.c_str());
        _curr_offset+=out;
    };
    ~M5FileOutput(){
        //nothing to do
    }
};

class StdFileOutput: public BaseFileOutput{
    size_t _curr_offset;
    FILE* fp;
    int fno;
    public:
    StdFileOutput(const char* _filename):BaseFileOutput(_filename),
    _curr_offset(0){
        fp=fopen(filename.c_str(),"w+");
        fno=fileno(fp);
    }
    size_t curr_offset()override{return _curr_offset;};
    void push(char* buffer,size_t len)override{
        size_t out=write(fno,buffer,len);
        _curr_offset+=out;
    };
    ~StdFileOutput(){
        printf("closing output file:%s\n",filename.c_str());
        fclose(fp);
    }
};
class StreamFileOutput: public BaseFileOutput{
    size_t _curr_offset;

    std::vector<char> streamed_out;
    public:
    StreamFileOutput(const char* _filename):BaseFileOutput(_filename),
    _curr_offset(0){
        streamed_out.resize(200000000,'\0');
    }
    size_t curr_offset()override{return _curr_offset;};
    void push(char* buffer,size_t len)override{
        if(len+curr_offset()>streamed_out.size()){
            streamed_out.resize(streamed_out.size()*2,'\0');
        }
        memcpy(streamed_out.data()+curr_offset(),buffer,len);
        _curr_offset+=len;
    };

    ~StreamFileOutput(){
        FILE* fp;
        int fno;
        size_t len=curr_offset();
        printf("closing output file:%s,(s=%s,len=%li)\n",filename.c_str(),to_human_size(len).c_str(),len);
        fp=fopen(filename.c_str(),"w+");
        fno=fileno(fp);
        write(fno,streamed_out.data(),curr_offset());
        fclose(fp);
    }
};


extern bool M5_MODE;

BaseFileOutput& BaseFileOutput::get_file(const char* filename){
    if(M5_MODE){
        //leaking memory here but I don't care
        BaseFileOutput* m5file=new M5FileOutput(filename);
        return *(m5file);
    }else{
        return filename_to_object(filename);
    }
}


BaseFileOutput* BaseFileOutput::new_file(const char* filename){
    if(M5_MODE){
        return new M5FileOutput(filename);
    }else{
        return new StreamFileOutput(filename);
    }
}