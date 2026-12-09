#import "Core/SGCore.h"
#import "Settings/SGPageStyle.h"
#import "About.h"

// A small, static directory of public sideloading repositories. Keeping the list in
// the tweak avoids a network fetch merely to render the settings page; each row
// opens the repository directly through the existing safe URL dispatcher.
static SGModRow *repositoryRow(NSString *name, NSString *url, NSString *symbol, NSInteger color) {
    return SGWithTile(SGLinkRow(name, url, url), symbol, SGColorRGB(color));
}

UIViewController *SGRepositoriesPage(void) {
    SGModPage *page = [[SGModPage alloc] initWithTitle:@"Repositories"
                                                 intro:@"Public repositories for sideloading apps and tools. Tap a row to open it in Safari."
                                              sections:@[
        SGSection(nil, @[
            repositoryRow(@"Alan's Gigantic Repo", @"https://fastsign.dev/repo.json", @"square.grid.2x2.fill", 0xB8F238),
            repositoryRow(@"Ksign Repository", @"https://github.com/Nyasami/Ksign", @"cat.fill", 0xF6B3C8),
            repositoryRow(@"LiveContainer", @"https://github.com/LiveContainer/LiveContainer", @"shippingbox.fill", 0x1677E8),
            repositoryRow(@"SideStore Team Picks", @"https://community-apps.sidestore.io/sidecommunity.json", @"arrow.up.forward.app.fill", 0x8B28E8),
            repositoryRow(@"Unbound App Repo", @"https://repo.unbound.rip/app-repo.json", @"cube.fill", 0x8F2536),
            repositoryRow(@"crystall1ne.dev", @"https://alt.crystall1ne.dev", @"sparkles", 0x777777),
        ])
    ] footer:nil];
    page.tiles = YES;
    return page;
}
