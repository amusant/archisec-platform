#include "pp_module.h"
#include "../ppc/pp.h"
#include <linux/kthread.h>

#include <linux/kallsyms.h>
#include <linux/interrupt.h>
#include <linux/irqchip/chained_irq.h>
#include <linux/clockchips.h>
#include <linux/irqdesc.h>

#include "pp_optee_hj.h"


typedef unsigned long (*kallsyms_lookup_name_t)(const char *name);
extern kallsyms_lookup_name_t kallsyms_lookup_name_restored;

void make_rodata_writable(void);
void make_rodata_readonly(void);

int  highjacked_invoke_func(struct tee_context *ctx, struct tee_ioctl_invoke_arg *arg, struct tee_param *param);
static struct tee_driver_ops *optee_ops_p;

struct pp_module_s* hj_pp_mod_ptr=NULL;
extern 
void setup_highjack(struct pp_module_s* ptr){
    //search all pointers needed
    hj_pp_mod_ptr=ptr;

    optee_ops_p = (void*) kallsyms_lookup_name_restored("optee_clnt_ops");

	tee_get_drvdata_p = (void*) kallsyms_lookup_name_restored("tee_get_drvdata");

	printk(KERN_INFO "PP_KERN_MODULE: SMCCC highjack optee_clnt_ops=%lx tee_get_drvdata=%lx\n",optee_ops_p,tee_get_drvdata_p);

	original_optee_invoke_func = optee_ops_p->invoke_func;

    make_rodata_writable();
	optee_ops_p->invoke_func = highjacked_invoke_func;
	make_rodata_readonly();

	printk(KERN_INFO "PP_KERN_MODULE: SMCCC highjack set up (ops:%lx,func:%lx)\n",(size_t)optee_ops_p,(size_t)original_optee_invoke_func);
}

void disable_highjack(void){
    if(original_optee_invoke_func!=NULL){
            optee_ops_p = (void*) kallsyms_lookup_name_restored("optee_ops");

	        tee_get_drvdata_p = (void*) kallsyms_lookup_name_restored("tee_get_drvdata");

			make_rodata_writable();

	        optee_ops_p->invoke_func = original_optee_invoke_func;

			make_rodata_readonly();
    }
}


static void highjacked_optee_smccc_smc(unsigned long a0, unsigned long a1, unsigned long a2, unsigned long a3, unsigned long a4, unsigned long a5, unsigned long a6, unsigned long a7, struct arm_smccc_res *res)
{
	int out=hj_pp_mod_ptr->hj_pre_entry_func(hj_pp_mod_ptr);
	original_optee_smccc_smc(a0, a1, a2, a3, a4, a5, a6, a7, res);
	//printk(KERN_INFO "PP_KERN_MODULE: SMCC caught by highjack (a0=%lx)\n",res->a0);
	if (res->a0 == OPTEE_SMC_RETURN_ETHREAD_LIMIT) {
		/*
		 * do nothing
		*/
	} else if (OPTEE_SMC_RETURN_IS_RPC(res->a0)) {
		//start detect and wait
		if(OPTEE_SMC_RETURN_GET_RPC_FUNC(res->a0) == OPTEE_SMC_RPC_FUNC_FOREIGN_INTR)
		{
            //foreign interrup received?
            out=hj_pp_mod_ptr->hj_post_entry_func(hj_pp_mod_ptr);
		}
	}
}
int  highjacked_invoke_func(struct tee_context *ctx, struct tee_ioctl_invoke_arg *arg, struct tee_param *param)
{
	struct optee *optee_p = tee_get_drvdata_p(ctx->teedev);
	printk(KERN_INFO "PP_KERN_MODULE: catching optee_smccc call\n");
	original_optee_smccc_smc = optee_p->smc.invoke_fn;
	optee_p->smc.invoke_fn = highjacked_optee_smccc_smc;

	int ret = original_optee_invoke_func(ctx, arg, param);

	optee_p->smc.invoke_fn = original_optee_smccc_smc;

	return ret;
}