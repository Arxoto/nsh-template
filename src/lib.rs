//! The app's Rust UI: its root component, which `nsh run`, `nsh package` and `cargo run` mount.

use nsh_base::theme;
use nsh_core::element::desktop::window as app_window;
use nsh_core::prelude::*;

#[native_module("wom-nsh/native")]
fn native(registry: &mut Registry) {
    registry.register::<MainView>();
}

/// rust 入口，创建窗口并渲染
#[component]
pub fn App() -> impl IntoElement {
    app_window().id("main").content(main_view)
}

/// tsx 入口，使用该组件去渲染
#[component]
pub fn MainView() -> impl IntoElement {
    view()
        .flex_1()
        .bg(move || theme().background)
        .text_color(move || theme().foreground)
        .child(
            view()
                .flex_1()
                .items_center()
                .justify_center()
                .gap_4()
                .child(text("Hello World")),
        )
}
