%global         __strip /bin/true
%global         bootstrap 1

%global         cross mips64-elf

Name:           gcc-%{cross}
Version:        12.2.0
%global         cross_binutils_version 2.40
Release:        1%{?dist}
Summary:        %{cross} gcc

License:        GPLv3+ and GPLv3+ with exceptions and GPLv2+ with exceptions and LGPLv2+ and BSD
URL:            http://gcc.gnu.org
Source0:        https://ftp.gnu.org/gnu/gcc/gcc-%{version}/gcc-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++ autoconf
BuildRequires:  glibc-devel >= 2.4.90-13
BuildRequires:  elfutils-devel >= 0.147
BuildRequires:  elfutils-libelf-devel >= 0.147
BuildRequires:  gmp-devel >= 4.1.2-8, mpfr-devel >= 2.2.1, libmpc-devel >= 0.8.1
BuildRequires:  zlib-devel, gettext, dejagnu, bison, flex, texinfo, sharutils
BuildRequires:  isl-devel 
BuildRequires:  binutils-%{cross} >= %{cross_binutils_version}
Requires:       binutils-%{cross} >= %{cross_binutils_version}

%description
%{cross} version of gcc


%prep
%autosetup -c

%package -n cpp-%{cross}
Summary: Cross-build binary utilities for %{cross}
Requires:       gcc-%{cross} == %{version}-%{release}
%description -n cpp-%{cross}
%{cross} version of cpp

%package -n gcc-c++-%{cross}
Summary: Cross-build binary utilities for %{cross}
Requires:       gcc-%{cross} == %{version}-%{release}
%description -n gcc-c++-%{cross}
%{cross} version of g++

%build

OPT_FLAGS=`echo %{optflags}|sed -e 's/\(-Wp,\)\?-D_FORTIFY_SOURCE=[12]//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-flto=auto//g;s/-flto//g;s/-ffat-lto-objects//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-m64//g;s/-m32//g;s/-m31//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-mfpmath=sse/-mfpmath=sse -msse2/g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/ -pipe / /g'`    
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/ -g / -g1 /g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-Werror=format-security/-Wformat-security/g'`

%define FLAGS \
CC="$CC" \
CXX="$CXX" \
CFLAGS="$OPT_FLAGS" \
CXXFLAGS="$OPT_FLAGS" \
CFLAGS_FOR_TARGET="-g -O2 -Wall -fexceptions" \
AR_FOR_TARGET=%{_bindir}/%{cross}-ar \
AS_FOR_TARGET=%{_bindir}/%{cross}-as \
LD_FOR_TARGET=%{_bindir}/%{cross}-ld \
NM_FOR_TARGET=%{_bindir}/%{cross}-nm \
OBJDUMP_FOR_TARGET=%{_bindir}/%{cross}-objdump \
RANLIB_FOR_TARGET=%{_bindir}/%{cross}-ranlib \
READELF_FOR_TARGET=%{_bindir}/%{cross}-readelf \
STRIP_FOR_TARGET=%{_bindir}/%{cross}-strip \
LDFLAGS='-Wl,-z,relro '

%{FLAGS} ./gcc-%{version}/configure \
    --with-arch=vr4300 \
    --with-tune=vr4300 \
    --bindir=%{_bindir} \
    --build=%{_target_platform} \
    --datadir=%{_datadir} \
    --disable-decimal-float \
    --disable-dependency-tracking \
    --disable-gold \
    --disable-libgcj \
    --disable-libgomp \
    --disable-libmpx \
    --disable-libquadmath \
    --disable-libssp \
    --disable-libunwind-exceptions \
    --disable-shared \
    --disable-silent-rules \
    --disable-sjlj-exceptions \
    --disable-threads \
    --with-ld=/usr/bin/%{cross}-ld \
    --enable-__cxa_atexit \
    --enable-checking=release \
    --enable-gnu-unique-object \
    --enable-initfini-array \
    --enable-languages=c,c++ \
    --enable-lto \
    --enable-nls \
    --enable-obsolete \
    --enable-plugin \
    --enable-targets=all \
    --exec-prefix=%{_exec_prefix} \
    --host=%{_target_platform} \
    --includedir=%{_includedir} \
    --infodir=%{_infodir} \
    --libexecdir=%{_libexecdir} \
    --localstatedir=%{_localstatedir} \
    --mandir=%{_mandir} \
    --prefix=%{_prefix} \
    --program-prefix=%{cross}- \
    --sbindir=%{_sbindir} \
    --sharedstatedir=%{_sharedstatedir} \
    --sysconfdir=%{_sysconfdir} \
    --target=%{cross} \
    --with-gcc \
    --with-gcc-major-version-only \
    --with-newlib \
    --with-isl \
    --with-plugin-ld=%{_bindir}/%{cross}-ld \
    --with-sysroot=%{_prefix}/%{cross}/sys-root \
    --with-system-libunwind \
    --with-system-zlib \
    --without-headers \
    --enable-multilib \
    --enable-gnu-indirect-function

%{FLAGS} make %{_smp_mflags} tooldir=%{_prefix} all-gcc all-target-libgcc

%install
make DESTDIR=%{buildroot} install-gcc install-target-libgcc
rm -rf %{buildroot}%{_datadir}/locale %{buildroot}%{_infodir} %{buildroot}%{_mandir}/man7

%files
%license gcc-%{version}/COPYING
%{_bindir}/%{cross}-gcc*
%{_bindir}/%{cross}-gcov*
%{_bindir}/%{cross}-lto-dump
%{_prefix}/lib/gcc/%{cross}
%{_libexecdir}/gcc/%{cross}
%{_mandir}/man1/%{cross}-*

%files -n gcc-c++-%{cross}
%{_bindir}/%{cross}-c++
%{_bindir}/%{cross}-g++

%files -n cpp-%{cross}
%{_bindir}/%{cross}-cpp

%changelog
* Wed Apr 19 2023 Jan Drögehoff <sentrycraft123@gmail.com> - 12.2.0-1
- Update to 12.2.0

* Wed May 18 2022 Jan Drögehoff <sentrycraft123@gmail.com> - 12.1.0-1
- Update to 12.1.0

* Sun Mar 27 2022 Jan Drögehoff <sentrycraft123@gmail.com> - 11.2.0-2
- rewrite spec

* Fri Dec 31 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 11.2.0-1
- Update to 11.2.0

* Sat Aug 22 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 10.2.1-1
- Update to 10.2.1

* Sat Jun 06 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 10.1.0-1
- Initial Release


