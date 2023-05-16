#include<stdio.h>
#include <string.h>
void mbed_demo(char* );

char* filename="mnt/private.pem";
void argparse(int argc,char** argv){

    int i=0;
    while(argc>i)
    {
        if(strcmp(argv[i],"-key")==0){
            i++;
            if(argc>i)
                filename=argv[i];
        }
        i++;
    }
    
}

int main(int argc,char** argv){
   argparse(argc,argv);
   printf("Hello world\n");
   mbed_demo(filename);

}