import { mount, Text, View } from "nsh";

import { MainView } from "wom-nsh/native";

mount(() => (
  <>
    <View class="flex-1">
      <View class="flex-1 items-center justify-center">
        <Text>Hello World by TSX</Text>
      </View>
    </View>
    <MainView></MainView>
  </>
));
