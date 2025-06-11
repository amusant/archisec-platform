// SPDX-License-Identifier: BSD-2-Clause
/*
 * Copyright (c) 2018, Linaro Limited
 */

#ifndef __ACIPHER_TA_H__
#define __ACIPHER_TA_H__

/* UUID of the acipher example trusted application */
#define TA_ACIPHER_UUID \
	{ 0xa734eed9, 0xd6a1, 0x4244, { \
		0xaa, 0x50, 0x7c, 0x99, 0x71, 0x9e, 0x7b, 0x7b } }


#define TA_RSA_KEY_SLOT 0
#define TA_AES_KEY_SLOT 1

/*
 * in	params[0].a key_slot
 * in	params[0].value.b key size
 */
#define TA_ACIPHER_CMD_GEN_KEY		0


/*
 * in	params[1].memref  input
 * out	params[2].memref  output
 */
#define TA_ACIPHER_CMD_ENCRYPT		1



/*
  * in	params[0].a key_slot
  * in	params[0].b key_size
  * in	params[1].memref  pub
  * in	params[2].memref  priv
  * in	params[3].memref  modulus
 */
#define TA_ACIPHER_CMD_LOAD_KEY		2


/*
  * in	params[0].a key_slot
  * in	params[0].b key_size
  * in	params[1].memref  pub
  * in	params[2].memref  modulus
 */
#define TA_ACIPHER_CMD_LOAD_PUB_KEY		3

/*
  * in	params[0].a key_slot
  * in	params[0].b key_size
  * in	params[1].memref  priv
  * in	params[2].memref  modulus
 */
#define TA_ACIPHER_CMD_LOAD_PRIV_KEY		4
/*

 */

#define TA_ACIPHER_CMD_DEMO_FUNC 5

/*
  * in	params[0].memref  prop
  * in	params[1].a  key_slot
  * in	params[1].b  key_type
  * in  params[2].a key_size
  * in	params[2].b tee_attribute_id
 */
#define TA_ACIPHER_CMD_LOAD_KEY_PROP		6

/*
 * TA_SECURE_STORAGE_CMD_READ_RAW - Create and fill a secure storage file
 * param[0] (memref) ID used the identify the persistent object
 * param[1] (memref) Raw data dumped from the persistent object
 * param[2] unused
 * param[3] unused
 */
#define TA_SECURE_STORAGE_CMD_READ_RAW		7

/*
 * TA_SECURE_STORAGE_CMD_WRITE_RAW - Create and fill a secure storage file
 * param[0] (memref) ID used the identify the persistent object
 * param[1] (memref) Raw data to be writen in the persistent object
 * param[2] unused
 * param[3] unused
 */
#define TA_SECURE_STORAGE_CMD_WRITE_RAW		8

/*
 * TA_SECURE_STORAGE_CMD_DELETE - Delete a persistent object
 * param[0] (memref) ID used the identify the persistent object
 * param[1] unused
 * param[2] unused
 * param[3] unused
 */
#define TA_SECURE_STORAGE_CMD_DELETE		9


/*
 * in	params[1].memref  input
 * out	params[2].memref  output
 */
#define TA_AES_CMD_ENCRYPT		10

#endif /* __ACIPHER_TA_H */
