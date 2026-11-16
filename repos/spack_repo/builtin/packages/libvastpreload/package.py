# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libvastpreload(MakefilePackage):
    """LD_PRELOAD library to inject O_DIRECT into file I/O.

    Intercepts open() calls of the C standard library and adds the O_DIRECT
    flag for files whose paths match newline-separated wildcard patterns
    given via the LD_VAST_PATHFILE environment variable. This allows
    O_DIRECT to be used without modifying application sources, including
    for MPI-IO."""

    homepage = "https://github.com/vast-data/vast-preload-lib"
    url = "https://github.com/vast-data/vast-preload-lib/archive/refs/tags/v1.0-7.tar.gz"

    license("LGPL-2.1-or-later")

    version("1.0-7", sha256="48cc27692724c42af884d1f4ae214ceae17e415d8ffe584cd4d140a43a1b9ebd")
    version("1.0-5", sha256="0b512dc71c5503dcfdd540b4b583a70f99d5b30e229a5a9e4197409e14b78199")
    version("1.0-3", sha256="8da98a83342081873798c5a6d7fa48799733f829f65d9309b16ea1fae124c72d")
    version("1.0-1", sha256="a551937cae06651cc10125c0689b5216d9f10cb81e6b8e902ab64cc58adb9ccf")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("boost+filesystem")

    def install(self, spec, prefix):
        mkdirp(prefix.lib)
        install(join_path("bin", "libvastpreload.so"), prefix.lib)
