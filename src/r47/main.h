#ifndef MAIN_H
#define MAIN_H
// ****************************************************************************
//  main.h                                                        DB48X project
// ****************************************************************************
//
//   File Description:
//
//     Defines for the main entry point
//
//
//
//
//
//
//
//
// ****************************************************************************
//   (C) 2022 Christophe de Dinechin <christophe@dinechin.org>
//   This software is licensed under the terms outlined in LICENSE.txt
// ****************************************************************************
//   This file is part of DB48X.
//
//   DB48X is free software: you can redistribute it and/or modify
//   it under the terms outlined in the LICENSE.txt file
//
//   DB48X is distributed in the hope that it will be useful,
//   but WITHOUT ANY WARRANTY; without even the implied warranty of
//   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
// ****************************************************************************

#define PROGRAM_NAME    "DB50X"
#define PROGRAM_VERSION DB48X_VERSION

// R47 keyboard: requires the DBR47 keymap.bin, see keymap_utils/keymaps/r47
#define PROGRAM_KEYMAP_ID 0x34524244
#define DEFAULT_KEYMAP    "config/r47.48k"

#endif // MAIN_H
