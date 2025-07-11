
#include "host/main.h"
#include <strings.h>
#include <stdio.h>
static void usage(int argc, char *argv[])
{
	const char *pname = "acipher";
	
	if (argc)
		pname = argv[0];
	fprintf(stderr, "usage: %s [-key-size <key_size>] [-demo] [-key <keyfile>] <string to encrypt>\n", pname);
	exit(1);
}

#define INCR_ARG(i,argc) i++; if(i>=argc) break;

const char* default_keyfile="private.pem";
void get_args(int argc, char *argv[], size_t *key_size, void **inbuf,
		     size_t *inbuf_len, char** keyfile)
{
	char *ep;
	long ks;
    *keyfile=default_keyfile;
	if (argc <2) {
		warnx("Unexpected number of arguments %d (expected 2)",
		      argc - 1);
		usage(argc, argv);
	}
    int i=0;
    while(i<argc){
        if(argv[i][0]=='-'){//optional
            if(strcmp(argv[i],"-demo")==0){
		        DEMO_MODE=1;
            }else if(strcmp(argv[i],"-sec-store")==0){
		        SEC_STORAGE_MODE=1;
            }else if(strcmp(argv[i],"-key")==0){
                INCR_ARG(i,argc);
                *keyfile=argv[i];
            }else if(strcmp(argv[i],"-key-size")==0){
                INCR_ARG(i,argc);
                ks = strtol(argv[i], &ep, 0);
                if (*ep) {
			        warnx("cannot parse key_size \"%s\"", argv[1]);
			        usage(argc, argv);
		        }
                if (ks < 0 || ks == LONG_MAX) {
			        warnx("bad key_size \"%s\" (%ld)", argv[i], ks);
			        usage(argc, argv);
		         }
		        *key_size = ks;
            }else{
                warnx("unknow optional argument \"%s\"", argv[i]);
                usage(argc, argv);
            }
        }else{
            *inbuf = argv[i];
	        *inbuf_len = strlen(argv[i]);
        }
        INCR_ARG(i,argc);
    }	
}