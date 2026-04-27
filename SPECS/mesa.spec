%bcond_with 32bit

Name:           mesa
Version:        25.3.1
Release:        1%{?dist}
Summary:        The main Mesa package providing OpenGL, Vulkan, and other graphics APIs
Summary(ru):    Основной пакет Mesa: реализации OpenGL, Vulkan и других графических API

License:        MIT
URL:            http://www.mesa3d.org
Source0:        https://mesa.freedesktop.org/archive/mesa-%{version}.tar.xz
Source1:        Mesa-MLAA-License-Clarification-Email.txt

# Patch0:      https://www.linuxfromscratch.org/patches/blfs/12.2/mesa-add_xdemos-2.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  cmake
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  gcc
BuildRequires:  make

# Python bits for mesa build system
BuildRequires:  python3-mako
BuildRequires:  python3-markupsafe
BuildRequires:  python3-ply
BuildRequires:  python3-setuptools
BuildRequires:  python3-pyyaml

# Core graphics deps
BuildRequires:  pkgconfig(libdrm) >= 2.4.122
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libffi)

# X11/XCB stack (важно для platforms=x11)
BuildRequires:  xorgproto
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xxf86vm)
BuildRequires:  pkgconfig(xshmfence)

BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-dri2)
BuildRequires:  pkgconfig(xcb-dri3)
BuildRequires:  pkgconfig(xcb-glx)
BuildRequires:  pkgconfig(xcb-present)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-sync)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(x11-xcb)

# Wayland
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  wayland-protocols-devel

# Vulkan build headers (не только loader!)
BuildRequires:  pkgconfig(vulkan)

# Shader / SPIR-V toolchain
BuildRequires:  glslang-devel

# LLVM (важно для r300/r600/radeonsi/llvmpipe и иногда swrast Vulkan)
BuildRequires:  llvm-devel
BuildRequires:  clang

# Video acceleration (если включаешь video-codecs)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(vdpau)

# libclc часто нужен для iris и nouveau vulkan (GLFS)
BuildRequires:  libclc
BuildRequires:  lm_sensors-devel
BuildRequires:  libglvnd-devel

# Rust toolchain (нужен хотя бы если собираешь nouveau vulkan / rust bits)
BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  rustfmt
BuildRequires:  rust-bindgen
BuildRequires:  cbindgen

%description
Mesa is an open-source implementation of the OpenGL, Vulkan, OpenCL, and other graphics APIs. It provides both software and hardware-accelerated rendering of 2D and 3D graphics across a wide range of GPUs and Linux platforms. Mesa serves as the core graphics stack for Wayland, X11, DRM/KMS, and EGL environments, ensuring compatibility between applications and GPU drivers. Within NiceOS.Core, Mesa is built with LLVM optimizations and integrates Vulkan, VDPAU, and VAAPI drivers to support modern graphics standards and high-performance workloads.

%description -l ru
Mesa — реализация спецификаций OpenGL, Vulkan, OpenCL и других графических API с открытым исходным кодом. Библиотека обеспечивает программное и аппаратное ускорение рендеринга 2D и 3D-графики на различных видеокартах и платформах Linux. Mesa служит основным графическим стеком для Wayland, X11, DRM/KMS и EGL, обеспечивая совместимость между приложениями и драйверами GPU. В NiceOS.Core Mesa собирается с оптимизациями LLVM и интеграцией с драйверами Vulkan, VDPAU и VAAPI, гарантируя поддержку современных стандартов графики.

%package        vulkan-drivers
Summary:        Vulkan drivers for graphics processing units
Summary(ru):    Драйверы Vulkan для графических процессоров
Requires:       vulkan-loader
Recommends:     %{name}-dri-drivers = %{version}-%{release}
Requires:       (%{name}-dri-drivers = %{version}-%{release} if %{name}-dri-drivers)



%description vulkan-drivers
The vulkan-drivers subpackage provides Vulkan drivers implemented within Mesa for a variety of GPUs (Intel, AMD, Radeon, Nouveau, etc.). These drivers ensure Vulkan 1.x API compatibility, enabling hardware-accelerated rendering in modern games, graphics engines, and performance-demanding applications.

%description -l -vulkan-drivers
Подпакет vulkan-drivers включает драйверы Vulkan, реализованные в составе Mesa, для различных GPU (Intel, AMD, Radeon, Nouveau и др.). Эти драйверы обеспечивают совместимость с API Vulkan 1.x и позволяют использовать аппаратное ускорение рендеринга в современных играх и приложениях.

%package        libgbm
Summary:        GBM library for buffer management
Summary(ru):    Библиотека GBM для управления буферами
Requires:       expat
Requires:       libdrm
Requires:       libwayland-server
Requires:       %{name}-dri-drivers
Provides:       libgbm

%description libgbm
The GBM (Generic Buffer Management) library provides an abstraction layer for managing graphics buffers in non-X environments. It is used with EGL and DRM to create buffers compatible with OpenGL and Vulkan drivers, and serves as a core component of Wayland compositors.

%description -l ru libgbm
GBM (Generic Buffer Management) — абстрактный интерфейс для управления графическими буферами в средах без X-сервера. Используется с EGL и DRM для создания буферов, совместимых с драйверами OpenGL/Vulkan, и является базовым компонентом Wayland-композиторов.

%package        libgbm-devel
Summary:        Development files for the GBM library
Summary(ru):    Файлы разработки для библиотеки GBM
Requires:       %{name}-libgbm = %{version}-%{release}
Provides:       libgbm-devel

%description -n %{name}-libgbm-devel
The libgbm-devel subpackage includes header files, static libraries and pkg-config definitions required for developing applications that use the GBM API.

%description -l ru -n %{name}-libgbm-devel
Подпакет libgbm-devel содержит заголовочные файлы, статические библиотеки и pkg-config-описания, необходимые для разработки приложений, использующих API GBM.

%package        devel
Summary:        Development files for Mesa
Summary(ru):    Файлы для разработки с использованием Mesa
Requires:       %{name} = %{version}-%{release}
Provides:       mesa-devel

%description -n %{name}-devel
The mesa-devel subpackage provides header files, symbolic links and configuration files for developing applications that use the OpenGL/EGL and related libraries shipped by Mesa.

%description -l ru -n %{name}-devel
Подпакет mesa-devel предоставляет заголовочные файлы, символьные ссылки и конфигурационные файлы для разработки приложений, использующих библиотеки OpenGL/EGL и связанные компоненты Mesa.

%package        dri-drivers
Summary:        DRI drivers for Mesa
Summary(ru):    Драйверы DRI для Mesa
Recommends:     %{name}-va-drivers
Provides:       mesa-dri-drivers

%description -n %{name}-dri-drivers
The dri-drivers subpackage provides DRI (Direct Rendering Infrastructure) drivers enabling hardware acceleration for OpenGL and OpenGL ES on various GPUs.

%description -l ru -n %{name}-dri-drivers
Подпакет dri-drivers включает драйверы DRI (Direct Rendering Infrastructure), обеспечивающие аппаратное ускорение OpenGL и OpenGL ES на различных GPU.

%package        libEGL
Summary:        Mesa EGL vendor library for GLVND
Summary(ru):    EGL vendor-библиотека Mesa для GLVND
Requires:       libglvnd-egl

%description libEGL
Mesa-provided EGL vendor library used by GLVND to implement EGL on top of Mesa drivers.

%description -l ru libEGL
EGL vendor-библиотека Mesa, используемая GLVND для реализации EGL поверх драйверов Mesa.

%package        libGLX
Summary:        Mesa GLX vendor library for GLVND
Summary(ru):    GLX vendor-библиотека Mesa для GLVND
Requires:       libglvnd-glx
Provides:       libGL

%description libGLX
Mesa-provided GLX vendor library used by GLVND to implement GLX on top of Mesa drivers.

%description -l ru libGLX
GLX vendor-библиотека Mesa, используемая GLVND для реализации GLX поверх драйверов Mesa.

%package        va-drivers
Summary:        VA-API drivers for Mesa
Summary(ru):    VA-API драйверы Mesa
Recommends:     %{name}-dri-drivers = %{version}-%{release}
Requires:       libva

%description va-drivers
VA-API (Video Acceleration API) drivers built from Mesa.

%description -l ru va-drivers
Драйверы VA-API (аппаратное ускорение видео), собранные из Mesa.


%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n %{name}-%{version} -p1
cp %{SOURCE1} docs/

%build
%meson \
    --buildtype=release \
    --wrap-mode=default \
    -Dplatforms=x11,wayland \
    -Dgbm=enabled \
    -Dgallium-drivers=auto \
    -Dgallium-rusticl=false \
    -Dgles1=enabled \
    -Dgles2=enabled \
    -Degl=enabled \
    -Dglvnd=enabled \
    -Dglx=dri \
    -Dopengl=true \
    -Dvulkan-layers=device-select \
    -Dlibunwind=disabled \
    -Dvalgrind=disabled \
    -Dvideo-codecs=all \
    -Dvulkan-drivers=auto \
    -Degl-native-platform=auto \
    %{nil}
%meson_build

%if %{with 32bit}
mkdir -p build32
pushd build32
meson setup --cross-file=lib32       \
            --prefix=/usr            \
            --libdir=/usr/lib32      \
            --buildtype=release      \
            -Dglvnd=enabled          \
            -Dplatforms=x11,wayland  \
            -Dgallium-drivers=auto   \
            -Dvulkan-drivers=auto    \
            -Dgles1=enabled          \
            -Dgles2=enabled          \
            -Degl=enabled            \
            -Dglx=dri                \
            -Dopengl=true            \
            -Dvulkan-layers=device-select \
            -Dvideo-codecs=all      \
            -Dvalgrind=disabled     \
            -Dlibunwind=disabled    \
            -Degl-native-platform=auto \
            .. &&
sed -i 's/\/usr\/lib\//\/usr\/lib32\//g' ./build.ninja &&

BINDGEN_EXTRA_CLANG_ARGS="-m32" ninja
popd
%endif

%install
%meson_install

rm -vf %{buildroot}%{_libdir}/libGLX_mesa.so
rm -vf %{buildroot}%{_libdir}/libEGL_mesa.so
rm -vf %{buildroot}%{_libdir}/libGLES*

# GLVND default provider for indirect GLX
ln -sf libGLX_mesa.so.0 %{buildroot}%{_libdir}/libGLX_system.so.0

%if %{with 32bit}
pushd build32
mkdir -pv /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32
mkdir -pv %{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/share
DESTDIR=$PWD/DESTDIR ninja install
cp -vr DESTDIR/usr/lib32/* /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32
if [ -d DESTDIR/usr/share/vulkan ]; then
    cp -vR DESTDIR/usr/share/vulkan %{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/share
fi
rm -rf DESTDIR
rm -vf %{buildroot}/usr/lib32/libGLX_mesa.so
rm -vf %{buildroot}/usr/lib32/libEGL_mesa.so
rm -vf %{buildroot}/usr/lib32/libGLES*
ln -sf libGLX_mesa.so.0 %{buildroot}/usr/lib32/libGLX_system.so.0
find /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32 -type f -name "*.so.*" -print -exec chmod -v 755 {} +
sleep 3
for lib in $(find /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32 -type f -name "*.so.*"); do
    if file "$lib" | grep -q "ELF 64-bit"; then
        echo "ERROR: !!!Found a 64-bit library in /usr/lib32: $lib" >&2
        file "$lib" >&2
        exit 1
    fi
done
find /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32 -name '*.la' -delete
popd
%endif

%ldconfig_scriptlets

%files
%doc docs/Mesa-MLAA-License-Clarification-Email.txt

%files libEGL
%{_datadir}/glvnd/egl_vendor.d/50_mesa.json
%{_libdir}/libEGL_mesa.so.*

%files libGLX
%dir %{_libdir}/gbm
%{_libdir}/gbm/dri_gbm.so
%{_libdir}/libgallium-*.so
%{_libdir}/libGLX_mesa.so.0*
%{_libdir}/libGLX_system.so.0*

%files vulkan-drivers
%{_libdir}/libvulkan_*.so*
%{_libdir}/libVkLayer_MESA*.so*
%{_datadir}/vulkan/icd.d/*.json
%{_datadir}/vulkan/implicit_layer.d/*.json

%files libgbm
%{_libdir}/libgbm.so.1*

%files libgbm-devel
%{_includedir}/gbm.h
%{_includedir}/gbm_backend_abi.h
%{_libdir}/libgbm.so
%{_libdir}/pkgconfig/gbm.pc

%files devel
%{_includedir}/EGL/*
%{_includedir}/GL/*
%{_libdir}/pkgconfig/dri.pc

%files dri-drivers
# %{_libdir}/libglapi.so.0*
%{_libdir}/dri/*_dri.so*
%{_libdir}/dri/libdril_dri.so*
%{_datadir}/drirc.d/*.conf

%files va-drivers
%{_libdir}/dri/*_drv_video.so*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 27 2026 NiceOS Team <niceos@ncsgp.ru> - 25.3.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
