// SPDX-License-Identifier: BSD-2-Clause
/*
 * Copyright (c) 2018, Linaro Limited
 */

#ifndef __ACIPHER_TA_H__
#define __ACIPHER_TA_H__

/* UUID of the acipher example trusted application */
#define TA_ATTACK_UUID \
	{ 0xca5ebff9, 0x7267, 0x48a4, { \
		0x82, 0x8d, 0xb3, 0xad, 0xaf, 0x12, 0x75, 0x60 } }

/*
 * in	params[0].value.a input
 * in	params[1].memref input
 * in	params[2].memref input
 * in	params[3].memref input
 */
#define TA_ATTACK_INIT		0


/*
 * in	params[1].memref  input
 * out	params[2].memref  output
 */
#define TA_ATTACK_START		1

/*
  
  * in	params[0].memref  pub
  * in	params[1].memref  priv
  * in	params[2].memref  modulus
 */
#define TA_ATTACK_RESULT		2


#endif /* __ACIPHER_TA_H */
