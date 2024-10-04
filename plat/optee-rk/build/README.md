# OP-TEE build.git

This git contains makefiles etc to be able to build a full OP-TEE developer
setup for the OP-TEE project.

All official OP-TEE documentation has moved to http://optee.readthedocs.io. The
pages that used to be here in this git can be found under [build] and [Device
specific information] at he new location for the OP-TEE documentation.

// OP-TEE core maintainers

[build]: https://optee.readthedocs.io/en/latest/building/index.html
[Device specific information]: https://optee.readthedocs.io/en/latest/building/devices/index.html


# Modifications

We modified and purge unecessary component from this git to create a bootrom that can use gem5 tools
and that is suitaible for our security envrionement needs.

If you don't need these feature you can rebuild a compatible bootrom with optee defaut buiding scripts.